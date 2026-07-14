"""
Storage Layer — SQLite + JSON file persistence.

Provides a unified interface for:
  - Storing pipeline run metadata and results (SQLite)
  - Saving experiment snapshots as JSON files
  - Future-proof interface for Firebase (pluggable)
"""

import json
import logging
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


from src.infrastructure.database import ThreadSafeTelemetryDB

class StorageManager:
    """Manages local SQLite database and JSON file persistence."""

    def __init__(self, db_path: str = "./data/pipeline.db", results_dir: str = "./mdr_results"):
        self.db_path = Path(db_path)
        self.results_dir = Path(results_dir)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.results_dir.mkdir(parents=True, exist_ok=True)
        self._conn: Optional[sqlite3.Connection] = None
        self.telemetry_db = ThreadSafeTelemetryDB(str(self.db_path.parent / "telemetry.duckdb"))
        self.telemetry_db.start()

    # -- Database ----------------------------------------------------------

    def connect(self) -> sqlite3.Connection:
        """Connect to SQLite database (creates if not exists)."""
        if self._conn is None:
            self._conn = sqlite3.connect(str(self.db_path))
            self._conn.row_factory = sqlite3.Row
            logger.info("Connected to SQLite: %s", self.db_path)
        return self._conn

    def initialize(self) -> None:
        """Create database tables if they don't exist."""
        conn = self.connect()
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS pipeline_runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT UNIQUE NOT NULL,
                disease TEXT NOT NULL,
                target TEXT NOT NULL,
                num_peptides INTEGER NOT NULL,
                status TEXT DEFAULT 'running',
                started_at REAL NOT NULL,
                finished_at REAL,
                results_path TEXT,
                metadata TEXT
            );

            CREATE TABLE IF NOT EXISTS step_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT NOT NULL,
                step_name TEXT NOT NULL,
                status TEXT DEFAULT 'pending',
                started_at REAL,
                finished_at REAL,
                result_json TEXT,
                error_message TEXT,
                FOREIGN KEY (run_id) REFERENCES pipeline_runs(run_id)
            );

            CREATE TABLE IF NOT EXISTS llm_requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                model_name TEXT NOT NULL,
                prompt_length INTEGER,
                response_length INTEGER,
                tokens_estimated INTEGER,
                timestamp REAL NOT NULL
            );

            CREATE INDEX IF NOT EXISTS idx_step_results_run
                ON step_results(run_id);
            CREATE INDEX IF NOT EXISTS idx_llm_requests_run
                ON llm_requests(run_id);
        """)
        conn.commit()
        logger.info("Database tables initialized")

        # Initialize DuckDB telemetry cache
        try:
            self.telemetry_db.start()
            logger.info("DuckDB telemetry cache initialized via ThreadSafeTelemetryDB pool")
        except Exception as e:
            logger.warning("Failed to initialize DuckDB telemetry pool: %s", e)

    def close(self) -> None:
        """Close database connections."""
        if self._conn:
            self._conn.close()
            self._conn = None
        if hasattr(self, "telemetry_db"):
            try:
                self.telemetry_db.shutdown()
            except Exception as e:
                logger.warning("Failed to close telemetry database: %s", e)

    # -- Pipeline runs -----------------------------------------------------

    def create_run(self, run_id: str, disease: str, target: str, num_peptides: int) -> None:
        conn = self.connect()
        conn.execute(
            """INSERT INTO pipeline_runs (run_id, disease, target, num_peptides, started_at)
               VALUES (?, ?, ?, ?, ?)""",
            (run_id, disease, target, num_peptides, time.time()),
        )
        conn.commit()

        # Mirror to DuckDB
        try:
            self.telemetry_db.execute_write("DELETE FROM telemetry_runs WHERE run_id = ?", (run_id,))
            self.telemetry_db.execute_write(
                "INSERT INTO telemetry_runs (run_id, disease, target, num_peptides, status, started_at) VALUES (?, ?, ?, ?, 'running', ?)",
                (run_id, disease, target, num_peptides, time.time())
            )
        except Exception as e:
            logger.warning("DuckDB run insertion failed: %s", e)

    def complete_run(self, run_id: str, results_path: str, metadata: Optional[Dict] = None) -> None:
        conn = self.connect()
        conn.execute(
            """UPDATE pipeline_runs
               SET status = 'complete', finished_at = ?, results_path = ?, metadata = ?
               WHERE run_id = ?""",
            (time.time(), results_path, json.dumps(metadata or {}), run_id),
        )
        conn.commit()

        # Mirror to DuckDB
        try:
            self.telemetry_db.execute_write(
                "UPDATE telemetry_runs SET status = 'complete', finished_at = ?, results_path = ? WHERE run_id = ?",
                (time.time(), results_path, run_id)
            )
        except Exception as e:
            logger.warning("DuckDB run completion failed: %s", e)

    def fail_run(self, run_id: str, error: str) -> None:
        conn = self.connect()
        conn.execute(
            """UPDATE pipeline_runs
               SET status = 'failed', finished_at = ?, metadata = ?
               WHERE run_id = ?""",
            (time.time(), json.dumps({"error": error}), run_id),
        )
        conn.commit()

        # Mirror to DuckDB
        try:
            self.telemetry_db.execute_write(
                "UPDATE telemetry_runs SET status = 'failed', finished_at = ? WHERE run_id = ?",
                (time.time(), run_id)
            )
        except Exception as e:
            logger.warning("DuckDB run failure recording failed: %s", e)

    def get_runs(self, limit: int = 20) -> List[Dict]:
        conn = self.connect()
        rows = conn.execute(
            "SELECT * FROM pipeline_runs ORDER BY started_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]

    # -- Step results ------------------------------------------------------

    def save_step(self, run_id: str, step_name: str, result: Any, status: str = "complete") -> None:
        conn = self.connect()
        conn.execute(
            """INSERT INTO step_results (run_id, step_name, status, started_at, finished_at, result_json)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (run_id, step_name, status, time.time(), time.time(), json.dumps(result, default=str)),
        )
        conn.commit()

        # Mirror to DuckDB
        try:
            self.telemetry_db.execute_write(
                "INSERT INTO telemetry_steps (run_id, step_name, status, result_json) VALUES (?, ?, ?, ?)",
                (run_id, step_name, status, json.dumps(result, default=str))
            )
        except Exception as e:
            logger.warning("DuckDB step save failed: %s", e)

    def save_step_error(self, run_id: str, step_name: str, error: str) -> None:
        conn = self.connect()
        conn.execute(
            """INSERT INTO step_results (run_id, step_name, status, started_at, finished_at, error_message)
               VALUES (?, ?, 'error', ?, ?, ?)""",
            (run_id, step_name, time.time(), time.time(), error),
        )
        conn.commit()

        # Mirror to DuckDB
        try:
            self.telemetry_db.execute_write(
                "INSERT INTO telemetry_steps (run_id, step_name, status, error_message) VALUES (?, ?, 'error', ?)",
                (run_id, step_name, error)
            )
        except Exception as e:
            logger.warning("DuckDB step error save failed: %s", e)

    def save_card_resistome(self, run_id: str, resistome_data: List[Dict]) -> None:
        """Save CARD resistance classifications to DuckDB."""
        try:
            rows = []
            for item in resistome_data:
                rows.append({
                    "run_id": run_id,
                    "gene_name": item.get("gene_name"),
                    "aro_accession": item.get("aro_accession"),
                    "drug_class": item.get("drug_class"),
                    "resistance_mechanism": item.get("resistance_mechanism")
                })
            if rows:
                self.telemetry_db.write("card_resistome", rows)
                logger.info("Saved CARD resistome results to DuckDB")
        except Exception as e:
            logger.warning("DuckDB CARD resistome save failed: %s", e)

    def save_string_interactome(self, run_id: str, interactome_data: List[Dict]) -> None:
        """Save STRING protein-protein interactome matrix to DuckDB."""
        try:
            rows = []
            for item in interactome_data:
                rows.append({
                    "run_id": run_id,
                    "protein_a": item.get("protein_a"),
                    "protein_b": item.get("protein_b"),
                    "network_score": item.get("network_score"),
                    "combined_score": item.get("combined_score", item.get("network_score"))
                })
            if rows:
                self.telemetry_db.write("string_interactome", rows)
                logger.info("Saved STRING interactome results to DuckDB")
        except Exception as e:
            logger.warning("DuckDB STRING interactome save failed: %s", e)

    def save_lens_patentability(self, run_id: str, patent_data: List[Dict]) -> None:
        """Save Lens patent screening results to DuckDB."""
        try:
            rows = []
            for item in patent_data:
                rows.append({
                    "run_id": run_id,
                    "peptide_id": item.get("peptide_id"),
                    "sequence": item.get("sequence"),
                    "patent_id": item.get("patent_id"),
                    "patent_title": item.get("patent_title"),
                    "similarity_score": item.get("similarity_score"),
                    "identity_pct": item.get("identity_pct", item.get("similarity_score", 0.0) * 100.0)
                })
            if rows:
                self.telemetry_db.write("lens_patentability", rows)
                logger.info("Saved Lens patentability results to DuckDB")
        except Exception as e:
            logger.warning("DuckDB Lens patentability save failed: %s", e)

    def save_vfdb_virulence(self, run_id: str, virulence_data: List[Dict]) -> None:
        """Save VFDB virulence classifications to DuckDB."""
        try:
            rows = []
            for item in virulence_data:
                rows.append({
                    "run_id": run_id,
                    "gene_name": item.get("gene_name"),
                    "vf_id": item.get("vf_id"),
                    "virulence_factor": item.get("virulence_factor"),
                    "category": item.get("category"),
                    "description": item.get("description")
                })
            if rows:
                self.telemetry_db.write("vfdb_virulence", rows)
                logger.info("Saved VFDB virulence results to DuckDB")
        except Exception as e:
            logger.warning("DuckDB VFDB virulence save failed: %s", e)

    def save_esm2_scores(self, run_id: str, esm2_data: List[Dict]) -> None:
        """Save ESM-2 evolutionary scores to DuckDB."""
        try:
            rows = []
            for item in esm2_data:
                rows.append({
                    "run_id": run_id,
                    "peptide_id": item.get("peptide_id"),
                    "sequence": item.get("sequence"),
                    "evolutionary_score": item.get("evolutionary_score"),
                    "entropy": item.get("entropy")
                })
            if rows:
                self.telemetry_db.write("esm2_scores", rows)
                logger.info("Saved ESM-2 evolutionary scores to DuckDB")
        except Exception as e:
            logger.warning("DuckDB ESM-2 scores save failed: %s", e)

    def save_swiss_adme(self, run_id: str, swiss_adme_data: List[Dict]) -> None:
        """Save SwissADME properties to DuckDB."""
        try:
            rows = []
            for item in swiss_adme_data:
                rows.append({
                    "run_id": run_id,
                    "peptide_id": item.get("peptide_id"),
                    "sequence": item.get("sequence"),
                    "gi_absorption": item.get("gi_absorption"),
                    "skin_permeability": item.get("skin_permeability"),
                    "lipophilicity_logp": item.get("lipophilicity_logp"),
                    "water_solubility": item.get("water_solubility")
                })
            if rows:
                self.telemetry_db.write("swiss_adme", rows)
                logger.info("Saved SwissADME properties to DuckDB")
        except Exception as e:
            logger.warning("DuckDB SwissADME save failed: %s", e)

    def save_protox3_toxicology(self, run_id: str, protox_data: List[Dict]) -> None:
        """Save ProTox-3 safety flags to DuckDB."""
        try:
            rows = []
            for item in protox_data:
                rows.append({
                    "run_id": run_id,
                    "peptide_id": item.get("peptide_id"),
                    "sequence": item.get("sequence"),
                    "carcinogenicity_flag": item.get("carcinogenicity_flag"),
                    "mutagenicity_flag": item.get("mutagenicity_flag"),
                    "organ_toxicity_flag": item.get("organ_toxicity_flag"),
                    "ld50_mg_kg": item.get("ld50_mg_kg")
                })
            if rows:
                self.telemetry_db.write("protox3_toxicology", rows)
                logger.info("Saved ProTox-3 toxicology to DuckDB")
        except Exception as e:
            logger.warning("DuckDB ProTox-3 save failed: %s", e)

    # -- JSON snapshots ----------------------------------------------------

    def save_snapshot(self, name: str, data: Any) -> Path:
        """Save an arbitrary data snapshot as a JSON file."""
        path = self.results_dir / f"{name}.json"
        with open(path, "w") as f:
            json.dump(data, f, indent=2, default=str)
        logger.info("Snapshot saved → %s", path)
        return path

    def load_snapshot(self, name: str) -> Optional[Any]:
        """Load a previously saved JSON snapshot."""
        path = self.results_dir / f"{name}.json"
        if not path.exists():
            return None
        with open(path) as f:
            return json.load(f)
