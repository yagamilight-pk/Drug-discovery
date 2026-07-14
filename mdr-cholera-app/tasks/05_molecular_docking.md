# Task 05: Molecular Docking

## Metadata
- **Task ID**: 05_molecular_docking
- **Trigger**: Auto (after Task 04 completes)
- **Timeout**: 30 minutes
- **Next Task**: 06_admet_screening
- **Priority**: High

## Description
Calculate binding affinities between peptide candidates and the target protein using AutoDock Vina. Rank candidates by predicted binding energy. Threshold: < -7.0 kcal/mol for further development.

## Steps
1. Prepare target protein structure (from PDB or Boltz API)
2. Prepare peptide structures (from Task 04)
3. For each peptide-target pair:
   a. Run AutoDock Vina docking (if installed) using --cpu 4 core constraint
   b. Fallback: estimate affinity from sequence properties
4. Calculate binding affinity (kcal/mol) and RMSD
5. Sort candidates by affinity (most negative = strongest)
6. Flag candidates passing -7.0 kcal/mol threshold

## Output
```json
{
  "docking": [
    {
      "peptide_id": "AMP_001",
      "target": "$TARGET",
      "binding_affinity_kcal_mol": -8.75,
      "rmsd_angstrom": 1.1,
      "passes_threshold": true,
      "center_x": "$GRID_METADATA",
      "center_y": "$GRID_METADATA",
      "center_z": "$GRID_METADATA"
    }
  ]
}
```

## Validation
- All affinities in range [-15.0, 0.0] kcal/mol
- RMSD >= 0

## Checkpoint
- **Checkpoint ID**: `molecular_docking`
- **Save**: Docking results, ranked candidate list

## Error Recovery
- If AutoDock Vina not installed: Use mock affinity estimation
- If docking fails for a peptide: Skip, log error, continue with remaining
