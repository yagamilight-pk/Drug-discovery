# Task 03: Peptide Generation

## Metadata
- **Task ID**: 03_peptide_generation
- **Trigger**: Auto (after Task 02 completes)
- **Timeout**: 10 minutes
- **Next Task**: 04_structure_prediction
- **Priority**: High

## Description
Generate antimicrobial peptide (AMP) candidates targeting the selected virulence factor. Primary source is the EDEN API (Basecamp Research); falls back to curated AMP databases and LLM-assisted design.

## Input
```json
{
  "target": "$TARGET",
  "num_peptides": 5,
  "mechanism": "outer_membrane_permeabilization"
}
```

## Steps
1. Attempt EDEN API call for peptide generation (if API key available)
2. If EDEN unavailable: select from curated AMP database
3. Validate all sequences (amino acid composition, length 5–60 aa)
4. Ensure positive net charge (K/R residues) for membrane activity
5. Assign unique IDs (AMP_001, AMP_002, ...)
6. Save candidates with metadata

## Output
```json
{
  "target": "$TARGET",
  "source": "curated_AMP_database",
  "candidates": [
    {"id": "AMP_001", "sequence": "KWKLFKKIGAVLKVL", "name": "$DISEASE-AMP-1"},
    {"id": "AMP_002", "sequence": "RLFDKIRQVIRKFL", "name": "$DISEASE-AMP-2"}
  ],
  "mechanism": "Outer membrane permeabilization + efflux inhibition"
}
```

## Validation
- Each sequence: 5–60 amino acids, standard residues only
- At least 1 positively charged residue (K or R)
- No duplicate sequences

## Checkpoint
- **Checkpoint ID**: `peptide_generation`
- **Save**: Candidate list, source, validation status

## Error Recovery
- If EDEN API fails: Use curated database (always available)
- If validation fails on a peptide: Skip that candidate, log warning
