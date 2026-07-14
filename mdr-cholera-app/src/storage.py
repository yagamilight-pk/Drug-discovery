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


class StorageManager:
    """Manages local SQLite database and JSON file persistence."""

    def __init__(self, db_path: str = "./data/pipeline.db", results_dir: str = "./mdr_cholera_results"):
        self.db_path = Path(db_path)
        self.results_dir = Path(results_dir)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.results_dir.mkdir(parents=True, exist_ok=True)
        self._conn: Optional[sqlite3.Connection] = None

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

    def close(self) -> None:
        """Close database connection."""
        if self._conn:
            self._conn.close()
            self._conn = None

    # -- Pipeline runs -----------------------------------------------------

    def create_run(self, run_id: str, disease: str, target: str, num_peptides: int) -> None:
        conn = self.connect()
        conn.execute(
            """INSERT INTO pipeline_runs (run_id, disease, target, num_peptides, started_at)
               VALUES (?, ?, ?, ?, ?)""",
            (run_id, disease, target, num_peptides, time.time()),
        )
        conn.commit()

    def complete_run(self, run_id: str, results_path: str, metadata: Optional[Dict] = None) -> None:
        conn = self.connect()
        conn.execute(
            """UPDATE pipeline_runs
               SET status = 'complete', finished_at = ?, results_path = ?, metadata = ?
               WHERE run_id = ?""",
            (time.time(), results_path, json.dumps(metadata or {}), run_id),
        )
        conn.commit()

    def fail_run(self, run_id: str, error: str) -> None:
        conn = self.connect()
        conn.execute(
            """UPDATE pipeline_runs
               SET status = 'failed', finished_at = ?, metadata = ?
               WHERE run_id = ?""",
            (time.time(), json.dumps({"error": error}), run_id),
        )
        conn.commit()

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

    def save_step_error(self, run_id: str, step_name: str, error: str) -> None:
        conn = self.connect()
        conn.execute(
            """INSERT INTO step_results (run_id, step_name, status, started_at, finished_at, error_message)
               VALUES (?, ?, 'error', ?, ?, ?)""",
            (run_id, step_name, time.time(), time.time(), error),
        )
        conn.commit()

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
