import logging
import threading
from typing import Any, Dict, List
from src.api_clients import (
    resolve_taxon_id,
    fetch_crossref_preprints,
    fetch_clinical_trials,
    fetch_vfdb_virulence,
    fetch_reactome_pathways,
    fetch_kegg_pathways,
    fetch_dailymed_therapies,
    fetch_ttd_landscape
)

logger = logging.getLogger(__name__)


class InvestigatorAgent:
    """Investigator Agent mines literature, maps taxonomy, targets, virulence and metabolic pathways."""

    def __init__(self, manager_agent):
        self.manager = manager_agent
        self._blackboard_lock = threading.Lock()

    def investigate_disease(self) -> Dict[str, Any]:
        """Runs the biological context-gathering subroutines and maps multi-omic disease profile."""
        blackboard = self.manager.blackboard
        disease = blackboard.get("disease", "disease")
        target = blackboard.get("target", "target")

        logger.info(f"[Investigator] Starting disease profile mining for: '{disease}' targeting: '{target}'")

        # Resolve Taxon ID
        taxon_id = resolve_taxon_id(disease)
        with self._blackboard_lock:
            blackboard["taxon_id"] = taxon_id

        # Async subagent background thread to query DailyMed and TTD landscape
        def fetch_competitor_landscape():
            try:
                logger.info(f"[Investigator-Subagent Thread] Fetching FDA therapies from DailyMed & targets from TTD...")
                dailymed_data = fetch_dailymed_therapies(disease)
                ttd_data = fetch_ttd_landscape(disease)
                with self._blackboard_lock:
                    blackboard["dailymed_therapies"] = dailymed_data
                    blackboard["ttd_landscape"] = ttd_data
                logger.info(f"[Investigator-Subagent Thread] Completed FDA drug & target landscape queries.")
            except Exception as e:
                logger.warning(f"[Investigator-Subagent Thread] Landscape queries failed: {e}")

        bg_thread = threading.Thread(target=fetch_competitor_landscape, daemon=True)
        bg_thread.start()
        with self._blackboard_lock:
            blackboard["landscape_thread"] = bg_thread

        # Retrieve preprints, clinical trials, and pathway mappings
        crossref_data = fetch_crossref_preprints(disease)
        clinical_trials = fetch_clinical_trials(disease)
        vfdb_data = fetch_vfdb_virulence(disease)
        reactome_pathways = fetch_reactome_pathways(target)
        kegg_pathways = fetch_kegg_pathways(target)

        with self._blackboard_lock:
            blackboard.update({
                "crossref_preprints": crossref_data,
                "clinical_trials": clinical_trials,
                "vfdb_virulence": vfdb_data,
                "reactome_pathways": reactome_pathways,
                "kegg_pathways": kegg_pathways
            })
        return blackboard
