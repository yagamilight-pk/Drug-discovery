#!/usr/bin/env python3
"""
Initialize Database — Create SQLite tables for the pipeline.

Usage:
    python scripts/init_database.py
    python scripts/init_database.py --db-path ./data/custom.db
"""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.storage import StorageManager


def main():
    parser = argparse.ArgumentParser(description="Initialize pipeline database")
    parser.add_argument("--db-path", default="./data/pipeline.db", help="SQLite database path")
    args = parser.parse_args()

    print(f"Initializing database at: {args.db_path}")
    storage = StorageManager(db_path=args.db_path)
    storage.initialize()
    storage.close()
    print("✅ Database initialized successfully")


if __name__ == "__main__":
    main()
