# Task 02: Genome Analysis

## Metadata
- **Task ID**: 02_genome_analysis
- **Trigger**: Auto (after Task 01 completes)
- **Timeout**: 10 minutes
- **Next Task**: 03_peptide_generation
- **Priority**: High

## Description
Analyse the *Vibrio cholerae* genome to identify virulence factors and
drug targets. Focus on colonization factors (tcpA), toxins (ctxAB),
and efflux pumps (acrAB-tolC) that confer multidrug resistance.

## Input
```json
{
  "organism": "Vibrio cholerae O1 El Tor",
  "genome_fasta": null,
  "target_gene": "tcpA"
}
```

## Steps
1. Load known V. cholerae virulence gene database
2. If FASTA file provided: parse with BioPython, identify CDS regions
3. Map virulence genes to locus tags and functions
4. Classify genes by essentiality (critical / high / moderate)
5. Query PubMed for recent resistance reports (optional, if API key available)
6. Save annotated target list

## Output
```json
{
  "virulence_genes": {
    "tcpA": {"function": "TCP pilus subunit", "essentiality": "critical"},
    "ctxAB": {"function": "Cholera toxin", "essentiality": "critical"},
    "acrAB": {"function": "MDR efflux pump", "essentiality": "high"}
  },
  "organism": "Vibrio cholerae O1 El Tor",
  "genome_size_bp": 4033460,
  "pipeline_ready": true
}
```

## Checkpoint
- **Checkpoint ID**: `genome_analysis`
- **Save**: Virulence gene list, target selection
- **Resume**: Load saved gene list, skip to Task 03

## Error Recovery
- If BioPython not available: Use built-in gene database (no FASTA parsing)
- If PubMed unreachable: Skip literature enrichment, use cached data
