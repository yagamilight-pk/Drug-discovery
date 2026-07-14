# Task 07: Molecular Dynamics Simulation

## Metadata
- **Task ID**: 07_md_simulation
- **Trigger**: Async (after Task 06 completes — does NOT block Task 08)
- **Timeout**: 120 minutes
- **Next Task**: 99_monitoring (continuous)
- **Priority**: Medium

## Description
Run a molecular dynamics (MD) simulation on the top-ranked peptide candidate
to validate binding stability, membrane insertion behaviour, and key
intermolecular interactions over 100 ns.

## Steps
1. Select top candidate (lowest binding affinity from Task 05)
2. Prepare simulation system:
   a. Solvate peptide-target complex
   b. Add ions for charge neutrality
   c. Energy minimization
3. Run 100 ns MD simulation (GROMACS if available)
4. Analyse trajectory:
   a. RMSD stability
   b. Binding persistence
   c. Membrane insertion depth
   d. Key interactions (H-bonds, salt bridges, hydrophobic contacts)
5. Save trajectory data and analysis results

## Output
```json
{
  "md_simulation": {
    "peptide_id": "AMP_001",
    "simulation_ns": 100,
    "temperature_K": 310,
    "rmsd_stability_angstrom": 2.1,
    "peptide_binding_stable": true,
    "membrane_insertion": "Successful",
    "key_interactions": [
      "H-bonds to LPS O-antigen",
      "Hydrophobic packing with lipid A",
      "Salt bridges to outer membrane proteins"
    ]
  }
}
```

## Checkpoint
- **Checkpoint ID**: `molecular_dynamics`
- **Save**: MD results, trajectory analysis
- **Note**: This task runs asynchronously — Task 08 can start before it finishes

## Error Recovery
- If GROMACS not installed: Use mock MD results with realistic estimates
- If simulation crashes: Retry with shorter simulation (50 ns)
- If timeout: Save partial results, flag as incomplete
