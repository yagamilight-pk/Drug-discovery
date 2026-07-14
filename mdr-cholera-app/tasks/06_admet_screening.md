# Task 06: ADMET Screening

## Metadata
- **Task ID**: 06_admet_screening
- **Trigger**: Auto (after Task 05 completes)
- **Timeout**: 15 minutes
- **Next Task**: 07_md_simulation (async)
- **Priority**: High

## Description
Predict ADMET (Absorption, Distribution, Metabolism, Excretion, Toxicity) properties, SwissADME pharmacokinetics, ProTox-3 safety flags, and patentability screening for all peptide candidates.

## Steps
1. Attempt Inductive Bio API call (if API key available).
2. If unavailable: estimate ADMET from sequence properties.
3. Calculate SwissADME properties: GI absorption, skin permeability (log Kp), lipophilicity (logP), water solubility, synthetic accessibility.
4. Calculate ProTox-3 safety and toxicity parameters: carcinogenicity flag, mutagenicity flag, organ-specific toxicity flag, and acute oral toxicity LD50 (mg/kg).
5. For each peptide:
   a. Predict absorption (oral bioavailability, intestinal permeability)
   b. Predict distribution (volume, protein binding)
   c. Predict metabolism (protease stability, CYP450 interactions)
   d. Predict excretion (route, half-life)
   e. Predict toxicity (hepatotoxicity, nephrotoxicity, mutagenicity)
6. Calculate overall ADMET score (0–1).
7. Flag gut-delivery-feasible candidates (score > 0.70).
8. Recommend optimization strategies.
9. Run sequence similarity queries against global patent document registries via The Lens API Scholarly Tier to proactively identify prior art intellectual property conflicts.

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
  "top_candidates_count": 3,
  "swiss_adme": [
    {
      "peptide_id": "AMP_001",
      "sequence": "$SEQUENCE",
      "gi_absorption": "High",
      "skin_permeability": -6.5,
      "lipophilicity_logp": 2.5,
      "water_solubility": "Soluble",
      "synthetic_accessibility": 3.2
    }
  ],
  "protox_toxicology": [
    {
      "peptide_id": "AMP_001",
      "sequence": "$SEQUENCE",
      "carcinogenicity_flag": "Inactive",
      "mutagenicity_flag": "Inactive",
      "organ_toxicity_flag": "None",
      "ld50_mg_kg": 950.0
    }
  ],
  "lens_patentability": [
    {
      "peptide_id": "AMP_001",
      "sequence": "$SEQUENCE",
      "patent_id": "US-1004123-A1",
      "patent_title": "Cationic antimicrobial peptides for treating Gram-negative bacterial infections",
      "similarity_score": 0.88,
      "identity_pct": 88.0
    }
  ]
}
```

## Validation
- All scores in range [0.0, 1.0]
- Toxicity classification: Low / Moderate / High
- SwissADME score and ProTox-3 safety flags present for every candidate

## Checkpoint
- **Checkpoint ID**: `admet_screening`
- **Save**: ADMET results, top candidate list, Lens patent screening list, SwissADME, and ProTox-3 data

## Error Recovery
- If Inductive Bio API fails: Use rule-based estimation
- If The Lens API is unreachable: Fallback to simulated sequence matching
- If SwissADME or ProTox-3 calculators fail: Fallback to local molecular descriptors and safety presets
