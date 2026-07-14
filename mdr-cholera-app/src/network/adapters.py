"""
Anti-Corruption Layer (ACL) — Isolates internal domain schemas from external API drift.

Maps incoming payloads from NCBI, UniProt, Crossref, ClinicalTrials.gov v2,
CARD, STRING-DB, RCSB PDB, and The Lens API through a deterministic
translation bridge so that upstream schema mutations never propagate
into our Pydantic v2 domain models.
"""

import logging
import re
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

# ── Canonical IUPAC single-letter residues ──────────────────────────
_IUPAC_AA = set("ACDEFGHIKLMNPQRSTVWY")

# ── Field Mapping Matrix ────────────────────────────────────────────
# Maps external API field names → internal domain field names.
# Each key is an API source; value is {external_field: internal_field}.

API_MAPPING_MATRIX: Dict[str, Dict[str, str]] = {
    "uniprot": {
        "primaryAccession": "accession",
        "uniProtkbId": "entry_name",
        "proteinDescription.recommendedName.fullName.value": "protein_name",
        "organism.scientificName": "organism",
        "genes[0].geneName.value": "gene_name",
        "sequence.value": "sequence",
    },
    "ncbi_taxonomy": {
        "TaxId": "taxon_id",
        "ScientificName": "organism",
    },
    "crossref": {
        "DOI": "doi",
        "title": "title",
        "author": "authors",
        "container-title": "source",
        "published-print.date-parts": "year",
    },
    "clinicaltrials": {
        "protocolSection.identificationModule.nctId": "nct_id",
        "protocolSection.identificationModule.briefTitle": "title",
        "protocolSection.sponsorCollaboratorsModule.leadSponsor.name": "sponsor",
        "protocolSection.statusModule.overallStatus": "status",
    },
    "card": {
        "model_name": "gene_name",
        "ARO_accession": "aro_accession",
        "drug_class.category": "drug_class",
        "resistance_mechanism.name": "resistance_mechanism",
    },
    "string_db": {
        "preferredName_A": "protein_a",
        "preferredName_B": "protein_b",
        "score": "combined_score",
    },
    "rcsb_pdb": {
        "identifier": "pdb_id",
        "rcsb_entry_info.resolution_combined": "resolution",
        "struct.title": "title",
    },
    "lens_api": {
        "lens_id": "patent_id",
        "title": "patent_title",
        "score": "similarity_score",
    },
}


# ── Sanitizer Functions ─────────────────────────────────────────────

def sanitize_sequence(raw: Any) -> str:
    """Strip non-IUPAC characters from a protein sequence string."""
    if not isinstance(raw, str):
        raw = str(raw) if raw else ""
    clean = raw.upper().replace("-", "").replace(" ", "").replace("\n", "").replace("\r", "")
    return "".join(c for c in clean if c in _IUPAC_AA)


def coerce_affinity(raw: Any) -> float:
    """Coerce a binding affinity value into [-15.0, 0.0] kcal/mol."""
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return -7.0  # safe sentinel
    return max(-15.0, min(0.0, val))


def coerce_score(raw: Any, low: float = 0.0, high: float = 1.0) -> float:
    """Coerce a generic score into [low, high] range."""
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return low
    return max(low, min(high, val))


def _safe_nested_get(data: Dict, dotted_key: str, default: Any = None) -> Any:
    """Traverse a nested dict using dot-separated key path."""
    keys = dotted_key.replace("[0]", ".0").split(".")
    current = data
    for k in keys:
        if isinstance(current, dict):
            current = current.get(k, default)
        elif isinstance(current, list):
            try:
                current = current[int(k)]
            except (IndexError, ValueError):
                return default
        else:
            return default
        if current is None:
            return default
    return current


# ── Adapter Class ───────────────────────────────────────────────────

class ExternalPayloadAdapter:
    """Translates external API responses into internal domain dictionaries."""

    @staticmethod
    def translate(source: str, raw_payload: Dict[str, Any]) -> Dict[str, Any]:
        """Generic translation using the API_MAPPING_MATRIX."""
        mapping = API_MAPPING_MATRIX.get(source, {})
        if not mapping:
            logger.warning(f"No mapping found for API source '{source}'. Passing through.")
            return raw_payload

        result: Dict[str, Any] = {}
        for ext_key, int_key in mapping.items():
            val = _safe_nested_get(raw_payload, ext_key)
            if val is not None:
                result[int_key] = val
        return result

    @staticmethod
    def translate_uniprot(raw: Dict[str, Any]) -> Dict[str, Any]:
        """Translate UniProt REST API response."""
        base = ExternalPayloadAdapter.translate("uniprot", raw)
        if "sequence" in base:
            base["sequence"] = sanitize_sequence(base["sequence"])
        return base

    @staticmethod
    def translate_ncbi(raw: Dict[str, Any]) -> Dict[str, Any]:
        """Translate NCBI Taxonomy E-Utilities response."""
        base = ExternalPayloadAdapter.translate("ncbi_taxonomy", raw)
        if "taxon_id" in base:
            try:
                base["taxon_id"] = int(base["taxon_id"])
            except (ValueError, TypeError):
                base["taxon_id"] = 0
        return base

    @staticmethod
    def translate_crossref(raw: Dict[str, Any]) -> Dict[str, Any]:
        """Translate Crossref works API response."""
        base = ExternalPayloadAdapter.translate("crossref", raw)
        # Flatten nested title list
        if isinstance(base.get("title"), list):
            base["title"] = base["title"][0] if base["title"] else "No Title"
        return base

    @staticmethod
    def translate_clinicaltrials(raw: Dict[str, Any]) -> Dict[str, Any]:
        """Translate ClinicalTrials.gov v2 API response."""
        return ExternalPayloadAdapter.translate("clinicaltrials", raw)

    @staticmethod
    def translate_card(raw: Dict[str, Any]) -> Dict[str, Any]:
        """Translate CARD resistance database response."""
        return ExternalPayloadAdapter.translate("card", raw)

    @staticmethod
    def translate_string(raw: Dict[str, Any]) -> Dict[str, Any]:
        """Translate STRING-DB interaction response."""
        base = ExternalPayloadAdapter.translate("string_db", raw)
        if "combined_score" in base:
            base["combined_score"] = coerce_score(base["combined_score"])
        return base

    @staticmethod
    def translate_pdb(raw: Dict[str, Any]) -> Dict[str, Any]:
        """Translate RCSB PDB search response."""
        return ExternalPayloadAdapter.translate("rcsb_pdb", raw)

    @staticmethod
    def translate_lens(raw: Dict[str, Any]) -> Dict[str, Any]:
        """Translate The Lens API patent response."""
        base = ExternalPayloadAdapter.translate("lens_api", raw)
        if "similarity_score" in base:
            base["similarity_score"] = coerce_score(base["similarity_score"])
        return base
