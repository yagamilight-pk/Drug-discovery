# MDR Cholera Drug Discovery Pipeline

Production-grade computational drug discovery pipeline for identifying novel antimicrobial peptides against multidrug-resistant *Vibrio cholerae*.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env.local
# Edit .env.local with your API keys (optional — runs with mocks if missing)

# 3. Initialize database
python scripts/init_database.py

# 4. Run pipeline
python scripts/run_pipeline.py --disease cholera --target tcpA --peptides 5

# 5. Check results
cat mdr_cholera_results/mdr_cholera_results.json
```

## Pipeline Steps

| Step | Tool | Input | Output |
|------|------|-------|--------|
| 1 | BioPython | V. cholerae genome | Virulence factors (tcpA, ctxAB, acrAB) |
| 2 | RDKit | Reference compounds | Drug-likeness scores |
| 3 | EDEN / LLM | Target protein | Peptide candidates |
| 4 | AlphaFold2 / Boltz | Peptide sequences | 3D structures (.pdb) |
| 5 | AutoDock Vina | Peptides + proteins | Binding affinities (kcal/mol) |
| 6 | Inductive Bio / RDKit | Peptides | ADMET properties |
| 7 | GROMACS | Top peptide | Molecular dynamics simulation |
| 8 | Claude / Gemini | All results | Research paper (.docx, .html) |

## Project Structure

```
mdr-cholera-app/
├── src/                 # Core Python package
├── tasks/               # Antigravity task definitions (9 files)
├── config/              # Configuration (LLM, MCP, storage, validation)
├── schemas/             # JSON schemas for data validation
├── scripts/             # Entry points and utilities
├── tests/               # Test suite
├── research-vault/      # Obsidian knowledge vault
├── requirements.txt     # Python dependencies
├── .env.example         # API key template
└── README.md            # This file
```

## Architecture

- **LLM Orchestration**: Auto-fallback chain (Gemini → Claude → ChatGPT → Local)
- **Storage**: SQLite for structured data, JSON snapshots per run
- **Validation**: Every pipeline step validated (FASTA, PDB, ADMET ranges)
- **Checkpoints**: Resume from any step on failure
- **Paper Generation**: Auto-generated Word (.docx) and HTML reports

## Requirements

- Python 3.11+
- Optional: RDKit, BioPython, AutoDock Vina, GROMACS, AlphaFold2
- All tools have graceful fallbacks — pipeline runs with mock data if tools are missing

## License

MIT
