# Task 04: Structure Prediction

## Metadata
- **Task ID**: 04_structure_prediction
- **Trigger**: Auto (after Task 03 completes)
- **Timeout**: 30 minutes
- **Next Task**: 05_molecular_docking
- **Priority**: High

## Description
Predict 3D structures for all peptide candidates using AlphaFold2 (local)
or Boltz API (cloud). Assess structural confidence (pLDDT) and identify
secondary structure motifs (alpha-helix, beta-hairpin).

## Steps
1. For each peptide candidate:
   a. Attempt AlphaFold2 local prediction (if installed)
   b. If unavailable: try Boltz API (if key available)
   c. Fallback: generate mock structure with estimated pLDDT
2. Calculate pLDDT confidence scores
3. Identify dominant secondary structure motif
4. Assess surface charge distribution
5. Save PDB files (or mock data)

## Output
```json
{
  "structures": [
    {
      "peptide_id": "AMP_001",
      "pdb_id": "AF_CHOLERA_000",
      "plddt_confidence": 0.87,
      "structure_motif": "alpha-helix",
      "surface_charge": "positive"
    }
  ]
}
```

## Checkpoint
- **Checkpoint ID**: `structure_prediction`
- **Save**: Structure list, PDB file paths, confidence scores

## Error Recovery
- If AlphaFold2 not installed: Try Boltz API
- If Boltz API fails: Use mock structures with estimated confidence
- If prediction takes >20 min per peptide: Timeout and use mock
