# Task 08: Paper Generation

## Metadata
- **Task ID**: 08_paper_generation
- **Trigger**: Auto (after Task 06 completes; incorporates Task 07 if available)
- **Timeout**: 20 minutes
- **Next Task**: None (final output)
- **Priority**: High

## Description
Automatically generate a structured research paper from all pipeline results.
Produces Word (.docx) and HTML formats with tables, figures, and references.

## Steps
1. Collect results from all completed steps (Tasks 01–07)
2. Generate document structure:
   a. Title, authors, date
   b. Abstract (summary of findings)
   c. Introduction (MDR cholera background)
   d. Methods (pipeline description)
   e. Results (tables for peptides, docking, ADMET)
   f. Discussion (interpretation, limitations)
   g. Conclusion (next steps)
3. Create data tables from structured results
4. Generate Word document (.docx) with formatting
5. Generate HTML report with dark-themed styling
6. Save to output directory
7. Optionally upload to Google Drive (if configured)

## Output
```json
{
  "outputs": {
    "docx": "mdr_cholera_results/MDR_Cholera_Drug_Discovery_Paper.docx",
    "html": "mdr_cholera_results/MDR_Cholera_Drug_Discovery_Report.html"
  },
  "sections": 7,
  "tables": 4,
  "word_count": 2500
}
```

## Checkpoint
- **Checkpoint ID**: `paper_generation`
- **Save**: Output file paths, generation metadata

## Error Recovery
- If python-docx not installed: Skip .docx, generate HTML only
- If results incomplete: Generate paper with available data, note gaps
