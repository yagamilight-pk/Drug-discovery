# Task 06: ADMET Screening

## Metadata
- **Task ID**: 06_admet_screening
- **Trigger**: Auto (after Task 05 completes)
- **Timeout**: 15 minutes
- **Next Task**: 07_md_simulation (async)
- **Priority**: High

## Description
Predict ADMET (Absorption, Distribution, Metabolism, Excretion, Toxicity)
properties for all peptide candidates. Critical for cholera: assess oral
bioavailability and intestinal absorption since delivery is oral/enteral.

## Steps
1. Attempt Inductive Bio API call (if API key available)
2. If unavailable: estimate ADMET from sequence properties
3. For each peptide:
   a. Predict absorption (oral bioavailability, intestinal permeability)
   b. Predict distribution (volume, protein binding)
   c. Predict metabolism (protease stability, CYP450 interactions)
   d. Predict excretion (route, half-life)
   e. Predict toxicity (hepatotoxicity, nephrotoxicity, mutagenicity)
4. Calculate overall ADMET score (0–1)
5. Flag gut-delivery-feasible candidates (score > 0.70)
6. Recommend optimization strategies

## Output
```json
{
  "admet": [
    {
      "peptide_id": "AMP_001",
      "absorption": "Good",
      "toxicity": "Low",
      "oral_bioavailability": 0.75,
      "overall_score": 0.82,
      "gut_delivery_feasible": true,
      "recommendation": "Optimize protease stability via D-amino acid substitution"
    }
  ],
  "top_candidates_count": 3
}
```

## Validation
- All scores in range [0.0, 1.0]
- Toxicity classification: Low / Moderate / High

## Checkpoint
- **Checkpoint ID**: `admet_screening`
- **Save**: ADMET results, top candidate list

## Error Recovery
- If Inductive Bio API fails: Use rule-based estimation (always available)
