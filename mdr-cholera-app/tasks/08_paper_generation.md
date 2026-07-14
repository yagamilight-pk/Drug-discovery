# Task 08: Paper Generation

## Metadata
- **Task ID**: 08_paper_generation
- **Trigger**: Auto (after Task 06 completes; incorporates Task 07 if available)
- **Timeout**: 20 minutes
- **Next Task**: None (final output)
- **Priority**: High

## Description
Automatically generate a structured research paper from all pipeline results, including CARD, STRING-DB, Lens patent data, and 3Dmol.js interactive 3D visualizations, verified by a three-layer validation engine.

## Steps
1. Collect results from all completed steps (Tasks 01–07)
2. Generate document structure (Abstract, Introduction, Methods, Results, Discussion, References).
3. Create data tables from structured results.
4. Generate Word document (.docx) with formatting.
5. Generate HTML report with dark-themed styling.
6. Programmatically render interactive 3D molecular visualization blocks of structural binding pockets using a native WebGL 3Dmol.js dashboard viewer.
7. Explicitly check for and create the local directory path `./google_drive` before copying/exporting web-viewable HTML files and high-resolution PNG snapshots to cleanly preserve cloud synchronization workspace assets.
8. Execute Three-Layer validation engine gates on generated manuscript draft:
   - **Layer 0 (Programmatic)**: Regular expression assertion check to block thermodynamic sign-inversion hallucinations (detect and block if negative ΔG binding affinities ≤ -6.0 kcal/mol are qualitatively labeled as "weak" or "poor", or affinities > -4.0 kcal/mol are qualitatively labeled as "strong" or "potent").
   - **Layer 1 (LLM Coherence)**: Verify academic flow and terms, requiring a `COHERENCE_CHECK: PASS` token.
   - **Layer 2 (LLM Fact-Check)**: Force structured JSON evaluation validation against ground-truth database rows.
9. Save verified documents to output directory.

## Output
```json
{
  "outputs": {
    "docx": "mdr_$DISEASE_results/MDR_$DISEASE_Drug_Discovery_Paper.docx",
    "html": "mdr_$DISEASE_results/MDR_$DISEASE_Drug_Discovery_Report.html",
    "viewer": "mdr_$DISEASE_results/MDR_$DISEASE_Docking_Viewer.html"
  },
  "validation_results": {
    "layer0_pass": true,
    "layer1_pass": true,
    "layer2_pass": true,
    "validated": true
  },
  "sections": 9,
  "tables": 6,
  "word_count": 2800
}
```

## Checkpoint
- **Checkpoint ID**: `paper_generation`
- **Save**: Output file paths, generation metadata, and validation verdicts

## Error Recovery
- If python-docx not installed: Skip .docx, generate HTML only
- If 3Dmol.js rendering fails: Fallback to static text representation
- If validation fails at any layer: Output debug reports and log to analytical telemetry
