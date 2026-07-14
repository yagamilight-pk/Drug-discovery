# Task 01: Pipeline Initialization

## Metadata
- **Task ID**: 01_pipeline_init
- **Trigger**: Manual (user starts pipeline)
- **Timeout**: 5 minutes
- **Next Task**: 02_genome_analysis
- **Priority**: Critical

## Description
Initialize the MDR cholera drug discovery pipeline. Verify all systems are
operational, test LLM connectivity, check tool availability, and prepare
the workspace for a new pipeline run.

## Input
```json
{
  "disease": "cholera",
  "target": "tcpA",
  "num_peptides": 5
}
```

## Steps
1. Generate unique run ID (`run_YYYYMMDD_HHMMSS`)
2. Initialize SQLite database (create tables if needed)
3. Test LLM connectivity (try each model in fallback order)
4. Check local tool availability (RDKit, BioPython, Vina, GROMACS)
5. Check MCP endpoint reachability (PubMed, ChEMBL, Open Targets)
6. Create output directory for this run
7. Save initialization results to database

## Output
```json
{
  "run_id": "run_20260713_160000",
  "systems_status": {
    "llm": "gemini-1.5-flash",
    "storage": "sqlite",
    "tools": {"rdkit": true, "biopython": true, "vina": false, "gromacs": false}
  },
  "ready": true
}
```

## Checkpoint
- **Checkpoint ID**: `init_complete`
- **Save**: Run ID, system status, tool availability
- **Resume**: Skip to Task 02 if checkpoint exists

## Error Recovery
- If no LLM is available: Alert user, suggest checking API keys
- If database fails: Try creating in alternative location
- If all tools missing: Continue with mock fallbacks (warn user)
