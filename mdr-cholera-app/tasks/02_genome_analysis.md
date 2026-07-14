# Task 02: Genome Analysis

## Metadata
- **Task ID**: 02_genome_analysis
- **Trigger**: Auto (after Task 01 completes)
- **Timeout**: 10 minutes
- **Next Task**: 03_peptide_generation
- **Priority**: High

## Description
Analyse the target pathogen genome to identify virulence factors, drug targets, CARD antibiotic resistome profile, and STRING network interactome.

## Input
```json
{
  "organism": "$DISEASE",
  "genome_fasta": null,
  "target_gene": "$TARGET"
}
```

## Steps
1. Load known target pathogen virulence gene database.
2. If FASTA file provided: parse with BioPython, identify CDS regions.
3. Map virulence genes to locus tags and functions.
4. Classify genes by essentiality (critical / high / moderate).
5. Query VFDB for verified virulence factors associated with the pathogen.
6. Programmatically query CARD database to map strain's specific resistome profile.
7. Connect to STRING-DB live REST API to generate target protein-protein interactome matrix.
8. Query PubMed for recent resistance reports.
9. Query Crossref works API for preprints matching the disease and target.
10. Query ClinicalTrials.gov v2 API for clinical trials matching the disease.
11. Save annotated target list and database findings.

## Output
```json
{
  "virulence_genes": {
    "$TARGET": {"function": "Target protein subunit", "essentiality": "critical"}
  },
  "organism": "$DISEASE",
  "card_resistome": [
    {
      "gene_name": "AMR_gene",
      "aro_accession": "ARO:3000000",
      "drug_class": "resistance_class",
      "resistance_mechanism": "resistance_mechanism"
    }
  ],
  "string_interactome": [
    {
      "protein_a": "$TARGET",
      "protein_b": "partner_protein",
      "network_score": 0.68,
      "combined_score": 0.68
    }
  ],
  "vfdb_virulence": [
    {
      "gene_name": "$TARGET",
      "vf_id": "VF0123",
      "virulence_factor": "Factor Name",
      "category": "Adherence",
      "description": "Virulence details"
    }
  ],
  "crossref_preprints": [
    {
      "doi": "10.1101/123456",
      "title": "Preprint Title",
      "authors": [{"given": "Author", "family": "Name"}],
      "source": "bioRxiv",
      "year": "2026"
    }
  ],
  "clinical_trials": [
    {
      "nct_id": "NCT01234567",
      "title": "Trial Title",
      "sponsor": "Sponsor Name",
      "status": "RECRUITING"
    }
  ],
  "pipeline_ready": true
}
```

## Checkpoint
- **Checkpoint ID**: `genome_analysis`
- **Save**: Virulence gene list, target selection, CARD resistome, STRING interactome, VFDB, Crossref, and ClinicalTrials data
- **Resume**: Load saved data and skip to Task 03

## Error Recovery
- If BioPython not available: Use built-in gene database
- If CARD or STRING-DB lookup fails: Fallback to local cached ontology models and scores
- If VFDB, Crossref or ClinicalTrials APIs fail: Use fallback structures to prevent pipeline blockages
