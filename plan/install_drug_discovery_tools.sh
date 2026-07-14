#!/bin/bash

# MDR Cholera Drug Discovery Toolkit Installation
# Installs: AutoDock Vina, RDKit, BioPython, AlphaFold2, GROMACS, Galaxy

set -e

echo "=========================================="
echo "MDR Cholera Drug Discovery Setup"
echo "=========================================="

# Check if conda is installed
if ! command -v conda &> /dev/null; then
    echo "ERROR: Conda not found. Install Miniconda first:"
    echo "https://docs.conda.io/projects/miniconda/en/latest/"
    exit 1
fi

# Create conda environment
echo "Creating conda environment..."
conda create -n drug_discovery python=3.11 -y

# Activate environment
source activate drug_discovery

echo ""
echo "1. Installing RDKit (cheminformatics)..."
conda install -c conda-forge rdkit -y

echo ""
echo "2. Installing BioPython (sequence analysis)..."
pip install biopython

echo ""
echo "3. Installing AutoDock Vina (molecular docking)..."
# Download and install precompiled Vina
mkdir -p ~/tools
cd ~/tools
wget https://vina.scripps.edu/download/autodock_vina_1_1_2_linux_x86.tar.gz
tar xzf autodock_vina_1_1_2_linux_x86.tar.gz
echo 'export PATH=$PATH:~/tools/autodock_vina_1_1_2_linux_x86/bin' >> ~/.bashrc
source ~/.bashrc

echo ""
echo "4. Installing GROMACS (molecular dynamics)..."
conda install -c conda-forge gromacs -y

echo ""
echo "5. Installing AlphaFold2..."
pip install alphafold-colabfold colabfold

echo ""
echo "6. Installing Galaxy (optional - server setup needed)..."
echo "Galaxy requires more setup. For local use, see: https://galaxyproject.org/admin/get-galaxy/"
echo "For now, installing Galaxy client tools..."
pip install galaxy-tool-util

echo ""
echo "7. Installing additional support libraries..."
pip install numpy scipy pandas matplotlib seaborn biopython requests pyyaml

echo ""
echo "=========================================="
echo "Installation Complete!"
echo "=========================================="
echo ""
echo "Verify installations:"
echo "  python -c 'import rdkit; print(rdkit.__version__)'"
echo "  python -c 'import Bio; print(Bio.__version__)'"
echo "  vina --help"
echo "  gmx --version"
echo "  python -c 'import alphafold; print(alphafold.__version__)'"
echo ""
echo "To activate the environment in future:"
echo "  conda activate drug_discovery"
echo ""
