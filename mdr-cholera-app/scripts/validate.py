#!/usr/bin/env python3
"""
Validate — Run validation checks on pipeline results.

Usage:
    python scripts/validate.py --results ./mdr_cholera_results/mdr_cholera_results.json
"""

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.validators import validate_step_output, validate_pipeline_config


def main():
    parser = argparse.ArgumentParser(description="Validate pipeline results")
    parser.add_argument("--results", required=True, help="Path to results JSON file")
    args = parser.parse_args()

    path = Path(args.results)
    if not path.exists():
        print(f"❌ File not found: {path}")
        sys.exit(1)

    with open(path) as f:
        results = json.load(f)

    print(f"Validating: {path}\n")

    total = 0
    passed = 0
    failed = 0

    for step_name in ["peptide_generation", "molecular_docking", "admet_screening"]:
        if step_name in results:
            checks = validate_step_output(step_name, results[step_name])
            for check in checks:
                total += 1
                if check.valid:
                    passed += 1
                    print(f"  ✅ {check.field}: {check.message}")
                else:
                    failed += 1
                    print(f"  ❌ {check.field}: {check.message}")

    print(f"\nResults: {passed}/{total} passed, {failed} failed")
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
