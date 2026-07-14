import logging
import os
from typing import Any, Dict, List
from src.api_clients import fetch_lens_patentability, fetch_swissadme_properties, fetch_protox3_toxicity

logger = logging.getLogger(__name__)


class LegalIPAgent:
    """Legal & IP Agent evaluates patent availability (Lens), SIB SwissADME, and ProTox-3 safety flags."""

    def __init__(self, manager_agent):
        self.manager = manager_agent

    def evaluate_patentability(self, peptide_candidates: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Run patentability screening via The Lens API query loops."""
        logger.info(f"[Legal] Auditing patentability for {len(peptide_candidates)} candidates via The Lens")
        results = []
        token = os.getenv("LENS_API_KEY")
        for cand in peptide_candidates:
            pep_id = cand.get("id")
            seq = cand.get("sequence")
            res = fetch_lens_patentability(pep_id, seq, token=token)
            results.append(res)
        return results

    def screen_admet_toxicology(self, candidates: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Screen ADMET properties (SwissADME) and mammalian organ toxicity (ProTox-3)."""
        logger.info(f"[Legal] Evaluating ADME absorption & ProTox-3 toxicity profiles")
        results = []
        for cand in candidates:
            seq_or_smiles = cand.get("sequence") or cand.get("smiles", "C")
            adme = fetch_swissadme_properties(cand.get("smiles", "CC"))
            tox = fetch_protox3_toxicity(seq_or_smiles)
            results.append({
                "peptide_id": cand.get("id", "MOL_000"),
                "sequence": seq_or_smiles,
                "gi_absorption": adme.get("gi_absorption"),
                "skin_permeability": adme.get("skin_permeability"),
                "lipophilicity_logp": adme.get("lipophilicity_logp"),
                "water_solubility": adme.get("water_solubility"),
                "carcinogenicity_flag": tox.get("carcinogenicity_flag"),
                "mutagenicity_flag": tox.get("mutagenicity_flag"),
                "organ_toxicity_flag": tox.get("organ_toxicity_flag"),
                "ld50_mg_kg": tox.get("ld50_mg_kg")
            })
        return results
