# MDR Multi-Agent Drug Discovery Swarm Engine

Production-grade, pathogen-agnostic computational drug discovery swarm engine for identifying novel antimicrobial peptides against multidrug-resistant bacterial pathogens.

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
python scripts/run_pipeline.py --disease tuberculosis --target rpoB --peptides 5

# 5. Check results
cat mdr_results/results.json
```

## Pipeline Steps

| Step | Tool / Agent | Input | Output |
|------|--------------|-------|--------|
| 1 | Investigator Agent | Pathogen genome / taxonomy | Virulence factors, disease profile, targets |
| 2 | Chemist Agent | Reference compounds | Drug-likeness, SMILES generation |
| 3 | Chemist Agent | Target protein | Peptide candidates generation |
| 4 | Chemist Agent | Peptide sequences | 3D structures (.pdb) via Boltz/AlphaFold |
| 5 | Chemist Agent | Peptides + proteins | Binding affinities via AutoDock Vina |
| 6 | Legal/IP Agent | Peptides | ADMET properties & FTO patent search |
| 7 | Chemist Agent | Top peptide | Molecular dynamics simulation (GROMACS) |
| 8 | Master Manager Agent | All results | Research paper (.docx, .html) via LLM validation |

## Project Structure

```
mdr-discovery-app/
├── src/                 # Core Python package (agents, database, prompt adapter, etc.)
├── config/              # Configuration (LLM, storage, validation rules)
├── schemas/             # Pydantic v2 data contracts and hardware limits
├── scripts/             # Entry points, bootstrap, and setup utilities
├── tests/               # Pytest test suite
├── research-vault/      # Obsidian knowledge vault
├── requirements.txt     # Python dependencies
├── .env.example         # API key template
└── README.md            # This file
```

## Architecture

- **Multi-Agent Swarm**: MasterManager, Investigator, Chemist, and Legal/IP agents communicating via a central Blackboard state.
- **Context Compression**: Auto-fallback and sliding-window context compression in the prompt adapter.
- **Analytical Telemetry**: Centralized writer queue pattern for DuckDB to avoid file-level write collisions.
- **Validation**: Programmatic target integrity and scientific falsification checks.
- **Checkpoints**: Step-level checkpointing for fault-tolerant execution.
- **Paper Generation**: Automatically generated Word (.docx) and HTML reports with 3D WebGL visualizations.

## Requirements

- Python 3.11+
- Optional: RDKit, BioPython, AutoDock Vina, GROMACS, AlphaFold2
- Graceful fallbacks and mock simulation options for all biological/computational tasks.

## License

MIT
