#!/usr/bin/env python3
"""
Run Pipeline — Main entry point for the MDR Cholera Drug Discovery Pipeline.

Usage:
    python scripts/run_pipeline.py --disease cholera --target tcpA --peptides 5
    python scripts/run_pipeline.py --help
"""

import argparse
import logging
import sys
import time
from datetime import datetime
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.pipeline import MDRCholeraPipeline
from src.paper_generator import PaperGenerator
from src.storage import StorageManager
from src.validators import validate_step_output

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("run_pipeline")


def main():
    parser = argparse.ArgumentParser(
        description="MDR Cholera Drug Discovery Pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/run_pipeline.py
  python scripts/run_pipeline.py --target tcpA --peptides 3
  python scripts/run_pipeline.py --output ./my_results --no-paper
        """,
    )
    parser.add_argument("--disease", default="cholera", help="Disease target (default: cholera)")
    parser.add_argument("--target", default="tcpA", help="Protein target (default: tcpA)")
    parser.add_argument("--peptides", type=int, default=5, help="Number of peptides to generate (default: 5)")
    parser.add_argument("--output", default="./mdr_cholera_results", help="Output directory")
    parser.add_argument("--no-paper", action="store_true", help="Skip paper generation")
    parser.add_argument("--no-validate", action="store_true", help="Skip output validation")
    parser.add_argument("--resume", action="store_true", help="Resume from last checkpoint")

    args = parser.parse_args()

    # Generate run ID
    run_id = f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    logger.info("=" * 60)
    logger.info("MDR %s Drug Discovery Pipeline", args.disease.title())
    logger.info("Run ID: %s", run_id)
    logger.info("Target: %s | Peptides: %d", args.target, args.peptides)
    logger.info("=" * 60)

    # Initialize storage
    storage = StorageManager(
        db_path=str(PROJECT_ROOT / "data" / "pipeline.db"),
        results_dir=args.output,
    )
    storage.initialize()
    storage.create_run(run_id, args.disease, args.target, args.peptides)

    # Initialize pipeline
    pipeline = MDRCholeraPipeline(output_dir=args.output)

    # Clear checkpoint if not resuming
    if not args.resume and pipeline.checkpoint.path.exists():
        pipeline.checkpoint.path.unlink()
        pipeline.checkpoint.completed = {}

    try:
        # Run pipeline
        results = pipeline.run(
            disease=args.disease,
            target=args.target,
            num_peptides=args.peptides,
        )

        # Save full results
        results_path = pipeline.save_results()

        # Validate outputs
        if not args.no_validate:
            logger.info("— Validating outputs —")
            all_valid = True
            for step_name in ["peptide_generation", "molecular_docking", "admet_screening"]:
                if step_name in results:
                    checks = validate_step_output(step_name, results[step_name])
                    for check in checks:
                        if not check.valid:
                            logger.warning("  ⚠ %s: %s", check.field, check.message)
                            all_valid = False
                        else:
                            logger.info("  ✓ %s: %s", check.field, check.message)
            if all_valid:
                logger.info("✅ All validation checks passed")
            else:
                logger.warning("⚠ Some validation checks had warnings")

        # Generate paper
        if not args.no_paper:
            logger.info("— Generating research paper —")
            paper_gen = PaperGenerator(results, output_dir=args.output)
            outputs = paper_gen.generate_all()
            for fmt, path in outputs.items():
                if path:
                    logger.info("  📄 %s → %s", fmt.upper(), path)

        # Save step results to database
        for step_name, step_data in results.items():
            if not step_name.startswith("_"):
                storage.save_step(run_id, step_name, step_data)

        storage.complete_run(run_id, str(results_path), results.get("_meta"))

        logger.info("=" * 60)
        logger.info("✅ Pipeline complete!")
        logger.info("Results: %s", results_path)
        logger.info("=" * 60)

    except Exception as exc:
        logger.error("Pipeline failed: %s", exc, exc_info=True)
        storage.fail_run(run_id, str(exc))
        sys.exit(1)
    finally:
        storage.close()


if __name__ == "__main__":
    main()
