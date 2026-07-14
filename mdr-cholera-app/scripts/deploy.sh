#!/usr/bin/env bash
# =====================================================================
# Deployment / Production Verification Script
# =====================================================================

set -e

echo "=== MDR Discovery Platform: Verification & Build Suite ==="

# 1. Activate venv
if [ -d "venv" ]; then
    source venv/Scripts/activate || source venv/bin/activate
fi

# 2. Run test suite with coverage enforcement (target: 90%)
echo "Running pytest coverage analysis..."
if python -m pytest tests/ --cov=src --cov=schemas --cov-fail-under=90 --cov-report=term-missing; then
    echo "====================================================================="
    echo "✅ SUCCESS: All tests passed with >= 90% code coverage!"
    echo "Platform is verified and ready for deployment."
    echo "====================================================================="
    exit 0
else
    echo "====================================================================="
    echo "❌ FAILURE: Tests failed or coverage fell below 90% threshold."
    echo "Platform is NOT ready for deployment. Please review errors above."
    echo "====================================================================="
    exit 1
fi
