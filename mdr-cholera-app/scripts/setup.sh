#!/usr/bin/env bash
# =====================================================================
# Setup & Bootstrap Script for MDR Discovery Platform
# =====================================================================

set -e

echo "=== MDR Discovery Platform: Bootstrap & Environment Verification ==="

# 1. Create directory grid
echo "Creating folder layout..."
mkdir -p data data/backups mdr_results research-vault config schemas src/core src/infrastructure src/network

# 2. Reclaim memory on Windows WSL if relevant
WSL_CONFIG_PATH="$USERPROFILE/.wslconfig"
if [ -n "$USERPROFILE" ] && [ -d "$USERPROFILE" ]; then
    echo "Windows host detected. Checking WSL2 configuration..."
    # Suggest/write autoMemoryReclaim setting if not present
    if [ ! -f "$WSL_CONFIG_PATH" ]; then
        echo -e "[wsl2]\nautoMemoryReclaim=dropcache" > "$WSL_CONFIG_PATH"
        echo "  → Created $WSL_CONFIG_PATH with autoMemoryReclaim=dropcache"
    else
        if ! grep -q "autoMemoryReclaim" "$WSL_CONFIG_PATH"; then
            echo -e "\n[wsl2]\nautoMemoryReclaim=dropcache" >> "$WSL_CONFIG_PATH"
            echo "  → Appended autoMemoryReclaim=dropcache to $WSL_CONFIG_PATH"
        fi
    fi
fi

# 3. Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# 4. Activate virtual environment
source venv/Scripts/activate || source venv/bin/activate

# 5. Install / upgrade pip and dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# 6. Execute environment check python script
python scripts/setup.py

echo "====================================================================="
echo "Bootstrap complete! You can now run the pipeline:"
echo "  python scripts/run_pipeline.py --disease tuberculosis --target rpoB"
echo "====================================================================="
