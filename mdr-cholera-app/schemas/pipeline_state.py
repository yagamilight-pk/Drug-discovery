"""
Pipeline State Models — Pydantic v2 runtime data contracts.

Enforces strict type boundaries, IUPAC validation, and value-range
constraints across all intermediate pipeline payloads. Uses
ConfigDict(extra='forbid') to reject unknown fields and
validate_assignment=True for mutation-safe reassignment.
"""

from __future__ import annotations

import re
from typing import Any, List, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

# Canonical 20 standard amino acids
_IUPAC_AA = set("ACDEFGHIKLMNPQRSTVWY")


# ── Target Profile ──────────────────────────────────────────────────

class TargetProfile(BaseModel):
    """Validated representation of a drug target and its disease context."""

    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
        validate_assignment=True,
    )

    disease: str = Field(..., min_length=1, description="Disease or condition string")
    target_gene: str = Field(..., min_length=1, description="Gene symbol (e.g. rpoB)")
    organism: str = Field(default="Unknown organism", description="Organism name")
    taxon_id: int = Field(default=0, ge=0, description="NCBI Taxonomy ID")
    accession: str = Field(default="", description="UniProt accession")
    sequence: str = Field(default="", description="Protein amino-acid sequence")

    @field_validator("sequence")
    @classmethod
    def validate_iupac_sequence(cls, v: str) -> str:
        if not v:
            return v
        clean = v.upper().replace("-", "").replace(" ", "").replace("\n", "")
        invalid = set(clean) - _IUPAC_AA
        if invalid:
            raise ValueError(f"Non-IUPAC residues detected: {invalid}")
        return clean


# ── Peptide Candidate ───────────────────────────────────────────────

class PeptideCandidate(BaseModel):
    """Single antimicrobial peptide candidate."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True)

    peptide_id: str = Field(..., min_length=1)
    sequence: str = Field(..., min_length=5)
    name: str = Field(default="")
    evolutionary_score: Optional[float] = Field(default=None, ge=0.0, le=1.0)
    entropy: Optional[float] = Field(default=None, ge=0.0, le=2.0)

    @field_validator("sequence")
    @classmethod
    def validate_peptide_sequence(cls, v: str) -> str:
        clean = v.upper().replace("-", "").replace(" ", "")
        invalid = set(clean) - _IUPAC_AA
        if invalid:
            raise ValueError(f"Non-IUPAC residues in peptide: {invalid}")
        return clean


# ── Docking Result ──────────────────────────────────────────────────

class DockingResult(BaseModel):
    """Molecular docking output with strict affinity bounds."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True)

    peptide_id: str
    sequence: str
    target: str
    binding_affinity_kcal_mol: float = Field(..., ge=-15.0, le=0.0)
    rmsd_angstrom: float = Field(default=0.0, ge=0.0)
    passes_threshold: bool = False
    source: str = "unknown"


# ── ADMET Result ────────────────────────────────────────────────────

class ADMETResult(BaseModel):
    """ADMET screening composite — scores bounded [0.0, 1.0]."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True)

    peptide_id: str
    sequence: str
    absorption: str = "Unknown"
    distribution: str = "Unknown"
    metabolism: str = "Unknown"
    excretion: str = "Unknown"
    toxicity: str = "Low"
    overall_score: float = Field(..., ge=0.0, le=1.0)
    oral_bioavailability: float = Field(default=0.0, ge=0.0, le=1.0)


# ── Screening Telemetry ────────────────────────────────────────────

class ScreeningTelemetry(BaseModel):
    """Aggregated screening run telemetry."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True)

    run_id: str = Field(..., min_length=1)
    disease: str = Field(..., min_length=1)
    target: str = Field(..., min_length=1)
    num_peptides: int = Field(..., ge=1)
    elapsed_seconds: float = Field(default=0.0, ge=0.0)
    steps_completed: int = Field(default=0, ge=0)
    status: str = Field(default="running")


# ── Intellectual Property Record ────────────────────────────────────

class IntellectualPropertyRecord(BaseModel):
    """Patent landscape and FTO evaluation record."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True)

    peptide_id: str
    sequence: str = ""
    patent_id: str = Field(default="NO_PATENT")
    patent_title: str = Field(default="")
    similarity_score: float = Field(default=0.0, ge=0.0, le=1.0)
    identity_pct: float = Field(default=0.0, ge=0.0, le=100.0)


# ── Pipeline Run State ──────────────────────────────────────────────

class PipelineRunState(BaseModel):
    """Top-level pipeline execution state aggregating all sub-results."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True)

    run_id: str
    target_profile: Optional[TargetProfile] = None
    peptide_candidates: List[PeptideCandidate] = Field(default_factory=list)
    docking_results: List[DockingResult] = Field(default_factory=list)
    admet_results: List[ADMETResult] = Field(default_factory=list)
    ip_records: List[IntellectualPropertyRecord] = Field(default_factory=list)
    telemetry: Optional[ScreeningTelemetry] = None
