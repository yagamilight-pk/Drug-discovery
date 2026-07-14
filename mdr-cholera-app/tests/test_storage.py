"""
Tests for the Storage Layer (SQLite + JSON).
"""

import json
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.storage import StorageManager


@pytest.fixture
def storage(tmp_path):
    sm = StorageManager(
        db_path=str(tmp_path / "test.db"),
        results_dir=str(tmp_path / "results"),
    )
    sm.initialize()
    yield sm
    sm.close()


class TestDatabaseInit:
    def test_creates_database(self, storage, tmp_path):
        assert (tmp_path / "test.db").exists()

    def test_idempotent_init(self, storage):
        # Should not error on double init
        storage.initialize()


class TestPipelineRuns:
    def test_create_and_get_run(self, storage):
        storage.create_run("run_001", "tuberculosis", "rpoB", 5)
        runs = storage.get_runs()
        assert len(runs) == 1
        assert runs[0]["run_id"] == "run_001"
        assert runs[0]["status"] == "running"

    def test_complete_run(self, storage):
        storage.create_run("run_002", "tuberculosis", "rpoB", 3)
        storage.complete_run("run_002", "/path/to/results.json", {"elapsed": 42})
        runs = storage.get_runs()
        assert runs[0]["status"] == "complete"

    def test_fail_run(self, storage):
        storage.create_run("run_003", "tuberculosis", "rpoB", 5)
        storage.fail_run("run_003", "Test error")
        runs = storage.get_runs()
        assert runs[0]["status"] == "failed"


class TestStepResults:
    def test_save_step(self, storage):
        storage.create_run("run_004", "tuberculosis", "rpoB", 5)
        storage.save_step("run_004", "genome_analysis", {"genes": 6})
        # No error = success (we don't expose a get_steps method yet)

    def test_save_step_error(self, storage):
        storage.create_run("run_005", "tuberculosis", "rpoB", 5)
        storage.save_step_error("run_005", "docking", "Vina not found")


class TestSnapshots:
    def test_save_and_load_snapshot(self, storage):
        data = {"peptides": [{"id": "AMP_001", "seq": "KWKL"}]}
        path = storage.save_snapshot("test_snapshot", data)
        assert path.exists()

        loaded = storage.load_snapshot("test_snapshot")
        assert loaded["peptides"][0]["id"] == "AMP_001"

    def test_load_missing_snapshot(self, storage):
        result = storage.load_snapshot("nonexistent")
        assert result is None
