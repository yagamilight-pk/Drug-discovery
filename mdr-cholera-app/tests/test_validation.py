"""
Tests for the Validation Framework.
"""

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.validators import (
    validate_peptide_sequence,
    validate_binding_affinity,
    validate_admet_score,
    validate_pipeline_config,
    validate_step_output,
    validate_target_integrity,
)


class TestPeptideSequenceValidation:
    def test_valid_sequence(self):
        result = validate_peptide_sequence("KWKLFKKIGAVLKVL")
        assert result.valid

    def test_too_short(self):
        result = validate_peptide_sequence("KWK")
        assert not result.valid
        assert "short" in result.message.lower()

    def test_too_long(self):
        result = validate_peptide_sequence("A" * 61)
        assert not result.valid
        assert "long" in result.message.lower()

    def test_invalid_characters(self):
        result = validate_peptide_sequence("KWK123LFKK")
        assert not result.valid
        assert "Invalid" in result.message

    def test_no_positive_charge(self):
        result = validate_peptide_sequence("AAAAAGGGGG")
        assert not result.valid
        assert "positively" in result.message.lower()

    def test_empty_sequence(self):
        result = validate_peptide_sequence("")
        assert not result.valid

    def test_hyphens_stripped(self):
        result = validate_peptide_sequence("KWK-LFK-KIGAVLKVL")
        assert result.valid


class TestBindingAffinityValidation:
    def test_strong_binder(self):
        result = validate_binding_affinity(-8.5)
        assert result.valid
        assert "strong" in result.message

    def test_moderate_binder(self):
        result = validate_binding_affinity(-5.5)
        assert result.valid
        assert "moderate" in result.message

    def test_weak_binder(self):
        result = validate_binding_affinity(-3.0)
        assert result.valid
        assert "weak" in result.message

    def test_positive_affinity(self):
        result = validate_binding_affinity(1.0)
        assert not result.valid

    def test_unrealistically_strong(self):
        result = validate_binding_affinity(-20.0)
        assert not result.valid


class TestADMETScoreValidation:
    def test_valid_score(self):
        result = validate_admet_score(0.75)
        assert result.valid

    def test_out_of_range(self):
        result = validate_admet_score(1.5)
        assert not result.valid

    def test_negative_score(self):
        result = validate_admet_score(-0.1)
        assert not result.valid

    def test_excellent_score(self):
        result = validate_admet_score(0.9)
        assert result.valid
        assert "excellent" in result.message


class TestPipelineConfigValidation:
    def test_valid_config(self):
        config = {"disease": "tuberculosis", "target": "rpoB", "num_peptides": 5}
        results = validate_pipeline_config(config)
        assert all(r.valid for r in results)

    def test_missing_field(self):
        config = {"disease": "tuberculosis"}
        results = validate_pipeline_config(config)
        failed = [r for r in results if not r.valid]
        assert len(failed) > 0

    def test_invalid_peptide_count(self):
        config = {"disease": "tuberculosis", "target": "rpoB", "num_peptides": 100}
        results = validate_pipeline_config(config)
        range_check = [r for r in results if r.field == "num_peptides_range"]
        assert len(range_check) == 1
        assert not range_check[0].valid


class TestStepOutputValidation:
    def test_peptide_generation_output(self):
        output = {
            "candidates": [
                {"id": "AMP_001", "sequence": "KWKLFKKIGAVLKVL"},
                {"id": "AMP_002", "sequence": "RLFDKIRQVIRKFL"},
            ]
        }
        results = validate_step_output("peptide_generation", output)
        assert all(r.valid for r in results)

    def test_docking_output(self):
        output = {
            "docking": [
                {
                    "peptide_id": "AMP_001",
                    "binding_affinity_kcal_mol": -8.5,
                    "center_x": 10.0,
                    "center_y": 10.0,
                    "center_z": 10.0,
                    "size_x": 20.0,
                    "size_y": 20.0,
                    "size_z": 20.0
                },
                {
                    "peptide_id": "AMP_002",
                    "binding_affinity_kcal_mol": -7.2,
                    "center_x": 10.0,
                    "center_y": 10.0,
                    "center_z": 10.0,
                    "size_x": 20.0,
                    "size_y": 20.0,
                    "size_z": 20.0
                },
            ]
        }
        results = validate_step_output("molecular_docking", output)
        assert all(r.valid for r in results)

    def test_admet_output(self):
        output = {
            "admet": [
                {"peptide_id": "AMP_001", "overall_score": 0.82},
                {"peptide_id": "AMP_002", "overall_score": 0.71},
            ]
        }
        results = validate_step_output("admet_screening", output)
        assert all(r.valid for r in results)

    def test_empty_output_fails(self):
        results = validate_step_output("peptide_generation", {"candidates": []})
        assert any(not r.valid for r in results)


class TestTargetIntegrityValidation:
    def test_valid_target(self):
        seq = "M" * 200
        result = validate_target_integrity(seq)
        assert result.valid

    def test_too_short_target(self):
        seq = "M" * 100
        result = validate_target_integrity(seq)
        assert not result.valid
        assert "length" in result.message.lower() or "short" in result.message.lower()

    def test_too_long_target(self):
        seq = "M" * 500
        result = validate_target_integrity(seq)
        assert not result.valid
        assert "length" in result.message.lower() or "long" in result.message.lower()

    def test_invalid_chars(self):
        seq = "M" * 200 + "X1"
        result = validate_target_integrity(seq)
        assert not result.valid
        assert "invalid" in result.message.lower()
