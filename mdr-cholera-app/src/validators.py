"""
Validation Framework — Input/output validation for every pipeline step.

Validates:
  - Peptide sequences (FASTA-like amino acid strings)
  - Binding affinities (kcal/mol range)
  - ADMET scores (0–1 range)
  - PDB structure files
  - Pipeline configuration
"""

import logging
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

VALID_AMINO_ACIDS = set("ACDEFGHIKLMNPQRSTVWY")


@dataclass
class ValidationResult:
    """Result of a single validation check."""

    field: str
    valid: bool
    message: str
    value: Any = None

    def __bool__(self) -> bool:
        return self.valid


def validate_target_integrity(sequence: str, min_len: int = 150, max_len: int = 400) -> ValidationResult:
    """Validate target sequence integrity.

    Rules:
      - Feature length between 150 and 400 amino acids
      - Enforce standard IUPAC canonical amino acid characters
    """
    clean = sequence.upper().replace("-", "").replace(" ", "").replace("\n", "").replace("\r", "")

    if not clean:
        return ValidationResult("target_integrity", False, "Empty sequence", sequence)

    if not (min_len <= len(clean) <= max_len):
        return ValidationResult(
            "target_integrity", False,
            f"Invalid target length ({len(clean)} aa, range [{min_len}, {max_len}])",
            sequence
        )

    invalid_chars = set(clean) - VALID_AMINO_ACIDS
    if invalid_chars:
        return ValidationResult(
            "target_integrity", False,
            f"Invalid IUPAC canonical residues: {invalid_chars}",
            sequence
        )

    return ValidationResult("target_integrity", True, f"Valid target sequence ({len(clean)} aa)", sequence)


def validate_peptide_sequence(sequence: str) -> ValidationResult:
    """Validate a peptide sequence string.

    Rules:
      - 5–60 amino acids
      - Only standard amino acid characters (+ hyphens for display)
      - At least 1 positively charged residue (K or R) for AMP activity
    """
    clean = sequence.upper().replace("-", "").replace(" ", "")

    if not clean:
        return ValidationResult("peptide_sequence", False, "Empty sequence", sequence)

    if len(clean) < 5:
        return ValidationResult("peptide_sequence", False, f"Too short ({len(clean)} aa, min 5)", sequence)

    if len(clean) > 60:
        return ValidationResult("peptide_sequence", False, f"Too long ({len(clean)} aa, max 60)", sequence)

    invalid_chars = set(clean) - VALID_AMINO_ACIDS
    if invalid_chars:
        return ValidationResult(
            "peptide_sequence", False,
            f"Invalid amino acids: {invalid_chars}", sequence
        )

    positive_charges = clean.count("K") + clean.count("R")
    if positive_charges == 0:
        return ValidationResult(
            "peptide_sequence", False,
            "No positively charged residues (K/R) — unlikely AMP", sequence
        )

    return ValidationResult("peptide_sequence", True, f"Valid ({len(clean)} aa, +{positive_charges} charge)", sequence)


def validate_binding_affinity(value: float) -> ValidationResult:
    """Validate a binding affinity value in kcal/mol.

    Rules:
      - Must be a float
      - Range: -15.0 to 0.0 kcal/mol
      - Strong binder: < -7.0
    """
    if not isinstance(value, (int, float)):
        return ValidationResult("binding_affinity", False, f"Not a number: {type(value)}", value)

    if value > 0.0:
        return ValidationResult("binding_affinity", False, f"Positive affinity ({value}) is non-physical", value)

    if value < -15.0:
        return ValidationResult("binding_affinity", False, f"Unrealistically strong ({value} kcal/mol)", value)

    strength = "strong" if value < -7.0 else "moderate" if value < -5.0 else "weak"
    return ValidationResult("binding_affinity", True, f"{value} kcal/mol ({strength} binder)", value)


def validate_admet_score(value: float) -> ValidationResult:
    """Validate an ADMET overall score.

    Rules:
      - Must be between 0.0 and 1.0
    """
    if not isinstance(value, (int, float)):
        return ValidationResult("admet_score", False, f"Not a number: {type(value)}", value)

    if not 0.0 <= value <= 1.0:
        return ValidationResult("admet_score", False, f"Out of range [0, 1]: {value}", value)

    quality = "excellent" if value >= 0.8 else "good" if value >= 0.6 else "poor"
    return ValidationResult("admet_score", True, f"{value} ({quality})", value)


def validate_pdb_file(path: str) -> ValidationResult:
    """Validate that a PDB file exists and has basic structure."""
    p = Path(path)

    if not p.exists():
        return ValidationResult("pdb_file", False, f"File not found: {path}", path)

    if not p.suffix.lower() in (".pdb", ".ent"):
        return ValidationResult("pdb_file", False, f"Not a PDB file: {p.suffix}", path)

    content = p.read_text(errors="ignore")
    atom_lines = [line for line in content.splitlines() if line.startswith(("ATOM", "HETATM"))]

    if len(atom_lines) < 10:
        return ValidationResult("pdb_file", False, f"Too few atoms ({len(atom_lines)})", path)

    return ValidationResult("pdb_file", True, f"Valid PDB ({len(atom_lines)} atoms)", path)


def validate_pipeline_config(config: Dict[str, Any]) -> List[ValidationResult]:
    """Validate a pipeline configuration dictionary."""
    results = []

    # Required fields
    for field in ["disease", "target", "num_peptides"]:
        if field not in config:
            results.append(ValidationResult(field, False, f"Missing required field: {field}"))
        else:
            results.append(ValidationResult(field, True, f"Present: {config[field]}"))

    # num_peptides range
    n = config.get("num_peptides", 0)
    if isinstance(n, int) and 1 <= n <= 20:
        results.append(ValidationResult("num_peptides_range", True, f"{n} peptides (valid)"))
    else:
        results.append(ValidationResult("num_peptides_range", False, f"num_peptides must be 1–20, got {n}"))

    return results


def validate_step_output(step_name: str, output: Dict[str, Any]) -> List[ValidationResult]:
    """Run step-specific validation on pipeline output.

    Returns a list of ValidationResults — all must pass for the step to be valid.
    """
    results: List[ValidationResult] = []

    if step_name == "peptide_generation":
        candidates = output.get("candidates", [])
        if not candidates:
            results.append(ValidationResult("candidates", False, "No candidates generated"))
        for pep in candidates:
            seq = pep["sequence"] if isinstance(pep, dict) else pep
            results.append(validate_peptide_sequence(seq))

    elif step_name == "molecular_docking":
        docking = output.get("docking", [])
        if not docking:
            results.append(ValidationResult("docking", False, "No docking results"))
        for dock in docking:
            results.append(validate_binding_affinity(dock.get("binding_affinity_kcal_mol", 0)))
            for coord in ["center_x", "center_y", "center_z", "size_x", "size_y", "size_z"]:
                val = dock.get(coord)
                if val is None or not isinstance(val, (int, float)):
                    results.append(ValidationResult(coord, False, f"Missing or invalid docking parameter: {coord}", val))
                else:
                    results.append(ValidationResult(coord, True, f"Valid docking parameter {coord}: {val}", val))

    elif step_name == "admet_screening":
        admet = output.get("admet", [])
        if not admet:
            results.append(ValidationResult("admet", False, "No ADMET results"))
        for a in admet:
            results.append(validate_admet_score(a.get("overall_score", -1)))

    else:
        # Generic check — output should not be empty
        if not output:
            results.append(ValidationResult(step_name, False, "Empty output"))
        else:
            results.append(ValidationResult(step_name, True, f"Output has {len(output)} keys"))

    return results
