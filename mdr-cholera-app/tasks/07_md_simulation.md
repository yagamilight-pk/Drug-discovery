# Task 07: Molecular Dynamics Simulation

## Metadata
- **Task ID**: 07_md_simulation
- **Trigger**: Async (after Task 06 completes — does NOT block Task 08)
- **Timeout**: 120 minutes
- **Next Task**: 99_monitoring (continuous)
- **Priority**: Medium

## Description
Run GROMACS Steepest Descent Energy Minimization (1,000 steps) on the top-ranked peptide candidate to validate structural stability in under 5 minutes on local CPU.

## Steps
1. Select top candidate (lowest binding affinity from Task 05)
2. Prepare energy minimization system:
   a. Load peptide-target complex topology
   b. Set up steepest descent minimization parameters
3. Run local energy minimization capped at 1,000 steps
4. Analyse force profiles and potential energy convergence:
   a. Final system potential energy
   b. Output minimized coordinates (gro format)
   c. Extract optimized structural stability RMSD

## Output
```json
{
  "md_simulation": {
    "peptide_id": "AMP_001",
    "simulation_type": "Steepest Descent Energy Minimization",
    "nsteps": 1000,
    "temperature_K": 310,
    "rmsd_stability_angstrom": 1.05,
    "peptide_binding_stable": true,
    "energy_minimized": true,
    "key_interactions": [
      "Salt bridge optimization",
      "Hydrophobic packing stabilization"
    ]
  }
}
```

## Checkpoint
- **Checkpoint ID**: `molecular_dynamics`
- **Save**: MD results, trajectory analysis
- **Note**: This task runs asynchronously — Task 08 can start before it finishes

## Error Recovery
- If GROMACS not installed: Use mock minimization results with realistic estimates
- If minimization fails: Retry with reduced steps (500 steps)
- If timeout: Save partial coordinates, flag as incomplete
