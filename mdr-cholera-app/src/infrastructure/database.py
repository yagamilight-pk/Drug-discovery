"""
ThreadSafeTelemetryDB — Single-writer, multi-reader DuckDB infrastructure.

Serializes all write actions through a single background daemon thread
with a queue.Queue to prevent file-level write collisions. Read operations
use dedicated thread-local read_only=True connection handles. Executes
PRAGMA force_checkpoint after every commit to truncate WAL allocations.

Implements AbstractTelemetryDB from src.core.interfaces.
"""

import atexit
import logging
import queue
import threading
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)

# Sentinel object to signal writer thread shutdown
_SHUTDOWN = object()


class ThreadSafeTelemetryDB:
    """Single-writer, multi-reader DuckDB pool for analytical telemetry.

    Usage:
        db = ThreadSafeTelemetryDB("data/telemetry.duckdb")
        db.start()
        db.write("telemetry_runs", [{"run_id": "R001", ...}])
        rows = db.read_query("SELECT * FROM telemetry_runs")
        db.shutdown()
    """

    def __init__(self, db_path: str = "data/telemetry.duckdb"):
        self._db_path = Path(db_path)
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._write_queue: queue.Queue = queue.Queue()
        self._writer_thread: Optional[threading.Thread] = None
        self._started = False
        self._local = threading.local()

    # ── Lifecycle ───────────────────────────────────────────────────

    def start(self) -> None:
        """Launch the background writer thread."""
        if self._started:
            return
        self._writer_thread = threading.Thread(
            target=self._writer_loop,
            name="DuckDB-Writer",
            daemon=True,
        )
        self._writer_thread.start()
        self._started = True
        atexit.register(self.shutdown)
        logger.info("ThreadSafeTelemetryDB writer started → %s", self._db_path)

    def shutdown(self) -> None:
        """Flush pending writes and close all connections."""
        if not self._started:
            return
        self._write_queue.put(_SHUTDOWN)
        if self._writer_thread and self._writer_thread.is_alive():
            self._writer_thread.join(timeout=10.0)
        self._started = False
        logger.info("ThreadSafeTelemetryDB writer stopped.")

    # ── Writer Thread ───────────────────────────────────────────────

    def _writer_loop(self) -> None:
        """Background loop draining the write queue."""
        try:
            import duckdb
        except ImportError:
            logger.error("duckdb not installed — writer thread exiting")
            return

        con = duckdb.connect(str(self._db_path))
        logger.info("DuckDB writer connection opened → %s", self._db_path)

        # Run schema initialization
        self._init_schema(con)

        while True:
            item = self._write_queue.get()
            if item is _SHUTDOWN:
                try:
                    con.execute("PRAGMA force_checkpoint")
                except Exception:
                    pass
                con.close()
                logger.info("DuckDB writer flushed and closed.")
                break

            try:
                if isinstance(item, tuple) and len(item) == 2 and isinstance(item[0], str):
                    sql, params = item
                    if isinstance(params, list) and len(params) > 0 and isinstance(params[0], dict):
                        # (table, rows) format
                        table, rows = sql, params
                        cols = list(rows[0].keys())
                        placeholders = ", ".join(["?"] * len(cols))
                        col_names = ", ".join(cols)
                        insert_sql = f"INSERT INTO {table} ({col_names}) VALUES ({placeholders})"
                        for row in rows:
                            values = tuple(row.get(c) for c in cols)
                            con.execute(insert_sql, values)
                        logger.debug("Wrote %d rows to %s", len(rows), table)
                    else:
                        # (raw_sql, params) format
                        if params is not None:
                            con.execute(sql, params)
                        else:
                            con.execute(sql)
                        logger.debug("Executed raw SQL on DuckDB: %s", sql)
                else:
                    logger.warning("Unknown write queue item format: %s", type(item))
                con.execute("PRAGMA force_checkpoint")
            except Exception as e:
                logger.warning("DuckDB writer loop transaction failed: %s", e)

    def _init_schema(self, con: Any) -> None:
        """Execute DDL from config/init_analytics.sql if it exists."""
        sql_path = Path("config/init_analytics.sql")
        if sql_path.exists():
            try:
                ddl = sql_path.read_text(encoding="utf-8")
                con.executescript(ddl)
                logger.info("DuckDB schema initialized from %s", sql_path)
            except Exception as e:
                logger.warning("Schema init from file failed: %s — using inline DDL", e)
                self._init_schema_inline(con)
        else:
            self._init_schema_inline(con)

    def _init_schema_inline(self, con: Any) -> None:
        """Inline DDL fallback."""
        con.executescript("""
            CREATE TABLE IF NOT EXISTS telemetry_runs (
                run_id VARCHAR PRIMARY KEY,
                disease VARCHAR,
                target VARCHAR,
                num_peptides INTEGER,
                status VARCHAR DEFAULT 'running',
                started_at DOUBLE,
                finished_at DOUBLE,
                results_path VARCHAR,
                metadata VARCHAR
            );
            CREATE TABLE IF NOT EXISTS telemetry_steps (
                run_id VARCHAR, step_name VARCHAR,
                status VARCHAR, result_json VARCHAR, error_message VARCHAR
            );
            CREATE TABLE IF NOT EXISTS card_resistome (
                run_id VARCHAR, gene_name VARCHAR,
                aro_accession VARCHAR, drug_class VARCHAR, resistance_mechanism VARCHAR
            );
            CREATE TABLE IF NOT EXISTS string_interactome (
                run_id VARCHAR, protein_a VARCHAR,
                protein_b VARCHAR, network_score DOUBLE, combined_score DOUBLE
            );
            CREATE TABLE IF NOT EXISTS lens_patentability (
                run_id VARCHAR, peptide_id VARCHAR, sequence VARCHAR,
                patent_id VARCHAR, patent_title VARCHAR,
                similarity_score DOUBLE, identity_pct DOUBLE
            );
            CREATE TABLE IF NOT EXISTS vfdb_virulence (
                run_id VARCHAR, gene_name VARCHAR, vf_id VARCHAR,
                virulence_factor VARCHAR, category VARCHAR, description VARCHAR
            );
            CREATE TABLE IF NOT EXISTS esm2_scores (
                run_id VARCHAR, peptide_id VARCHAR, sequence VARCHAR,
                evolutionary_score DOUBLE, entropy DOUBLE
            );
            CREATE TABLE IF NOT EXISTS swiss_adme (
                run_id VARCHAR, peptide_id VARCHAR, sequence VARCHAR,
                gi_absorption VARCHAR, skin_permeability DOUBLE,
                lipophilicity_logp DOUBLE, water_solubility VARCHAR
            );
            CREATE TABLE IF NOT EXISTS protox3_toxicology (
                run_id VARCHAR, peptide_id VARCHAR, sequence VARCHAR,
                carcinogenicity_flag VARCHAR, mutagenicity_flag VARCHAR,
                organ_toxicity_flag VARCHAR, ld50_mg_kg DOUBLE
            );

            CREATE UNIQUE INDEX IF NOT EXISTS idx_telemetry_runs_run_id ON telemetry_runs(run_id);
            CREATE INDEX IF NOT EXISTS idx_card_resistome_run_aro ON card_resistome(run_id, aro_accession);
            CREATE INDEX IF NOT EXISTS idx_string_interactome_run_score ON string_interactome(run_id, combined_score);
            CREATE INDEX IF NOT EXISTS idx_lens_patentability_run_identity ON lens_patentability(run_id, identity_pct DESC);
            CREATE INDEX IF NOT EXISTS idx_vfdb_run ON vfdb_virulence(run_id, gene_name);
            CREATE INDEX IF NOT EXISTS idx_esm2_run ON esm2_scores(run_id, peptide_id);
            CREATE INDEX IF NOT EXISTS idx_swiss_run ON swiss_adme(run_id, peptide_id);
            CREATE INDEX IF NOT EXISTS idx_protox_run ON protox3_toxicology(run_id, peptide_id);
        """)

    # ── Public Write Interface ──────────────────────────────────────

    def write(self, table: str, rows: List[Dict[str, Any]]) -> None:
        """Enqueue rows for asynchronous insertion into the named table."""
        if not self._started:
            self.start()
        self._write_queue.put((table, rows))

    def execute_write(self, sql: str, params: Optional[Tuple] = None) -> None:
        """Enqueue a raw SQL write transaction (UPDATE, DELETE, etc.) to the background writer thread."""
        if not self._started:
            self.start()
        self._write_queue.put((sql, params))

    # ── Public Read Interface ───────────────────────────────────────

    def _get_read_connection(self) -> Any:
        """Get or create a thread-local read-only DuckDB connection."""
        import duckdb
        if not hasattr(self._local, "read_con") or self._local.read_con is None:
            self._local.read_con = duckdb.connect(str(self._db_path), read_only=True)
        return self._local.read_con

    def read_query(self, sql: str, params: Optional[tuple] = None) -> List[Any]:
        """Execute a read-only SQL query and return all rows."""
        con = self._get_read_connection()
        try:
            if params:
                return con.execute(sql, params).fetchall()
            return con.execute(sql).fetchall()
        except Exception as e:
            logger.warning("DuckDB read query failed: %s", e)
            return []
