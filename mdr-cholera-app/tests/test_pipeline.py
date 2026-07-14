"""
Tests for the MDR Discovery Pipeline.

Tests each pipeline step independently and the full pipeline end-to-end.
"""

import json
import sys
import tempfile
from pathlib import Path

import pytest

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.pipeline import MDRDiscoveryPipeline, PipelineCheckpoint


@pytest.fixture
def pipeline(tmp_path):
    """Create a pipeline instance with a temporary output directory."""
    return MDRDiscoveryPipeline(output_dir=str(tmp_path / "results"))


@pytest.fixture
def output_dir(tmp_path):
    return tmp_path / "results"


class TestPipelineCheckpoint:
    def test_checkpoint_mark_and_check(self, tmp_path):
        cp = PipelineCheckpoint(tmp_path / "cp.json")
        assert not cp.is_done("step1")
        cp.mark("step1", {"data": 1})
        assert cp.is_done("step1")

    def test_checkpoint_persistence(self, tmp_path):
        path = tmp_path / "cp.json"
        cp1 = PipelineCheckpoint(path)
        cp1.mark("genome_analysis", {})

        cp2 = PipelineCheckpoint(path)
        assert cp2.is_done("genome_analysis")


class TestGenomeAnalysis:
    def test_returns_virulence_genes(self, pipeline):
        # Set disease and target first
        pipeline.disease = "tuberculosis"
        pipeline.target = "rpoB"
        result = pipeline.step_genome_analysis()
        assert "virulence_genes" in result
        assert len(result["virulence_genes"]) > 0
        assert result["pipeline_ready"] is True

    def test_saves_result_file(self, pipeline, output_dir):
        pipeline.disease = "tuberculosis"
        pipeline.target = "rpoB"
        pipeline.step_genome_analysis()
        assert (output_dir / "genome_analysis.json").exists()


class TestCompoundAnalysis:
    def test_with_default_smiles(self, pipeline):
        result = pipeline.step_compound_analysis()
        assert "compounds" in result
        assert len(result["compounds"]) > 0

    def test_with_custom_smiles(self, pipeline):
        result = pipeline.step_compound_analysis(["CCO", "CCCC"])
        assert "compounds" in result
        assert len(result["compounds"]) == 2

    def test_compound_properties(self, pipeline):
        result = pipeline.step_compound_analysis(["CCO"])
        compound = result["compounds"][0]
        assert "molecular_weight" in compound
        assert "logp" in compound
        assert "drug_like" in compound


class TestPeptideGeneration:
    def test_generates_correct_count(self, pipeline):
        result = pipeline.step_peptide_generation("rpoB", num_peptides=3)
        assert len(result["candidates"]) == 3

    def test_peptide_has_required_fields(self, pipeline):
        result = pipeline.step_peptide_generation("rpoB", num_peptides=1)
        pep = result["candidates"][0]
        assert "id" in pep
        assert "sequence" in pep
        assert "name" in pep

    def test_target_is_stored(self, pipeline):
        result = pipeline.step_peptide_generation("acrAB")
        assert result["target"] == "acrAB"


class TestStructurePrediction:
    def test_predicts_structures(self, pipeline):
        pipeline.step_peptide_generation("rpoB", 3)
        result = pipeline.step_structure_prediction()
        assert len(result["structures"]) == 3

    def test_structure_has_confidence(self, pipeline):
        pipeline.step_peptide_generation("rpoB", 1)
        result = pipeline.step_structure_prediction()
        assert 0 <= result["structures"][0]["plddt_confidence"] <= 1


class TestMolecularDocking:
    def test_docking_results(self, pipeline):
        pipeline.step_peptide_generation("rpoB", 3)
        result = pipeline.step_molecular_docking()
        assert len(result["docking"]) == 3

    def test_affinities_are_negative(self, pipeline):
        pipeline.step_peptide_generation("rpoB", 3)
        result = pipeline.step_molecular_docking()
        for dock in result["docking"]:
            assert dock["binding_affinity_kcal_mol"] < 0

    def test_sorted_by_affinity(self, pipeline):
        pipeline.step_peptide_generation("rpoB", 5)
        result = pipeline.step_molecular_docking()
        affinities = [d["binding_affinity_kcal_mol"] for d in result["docking"]]
        assert affinities == sorted(affinities)


class TestADMETScreening:
    def test_admet_results(self, pipeline):
        pipeline.step_peptide_generation("rpoB", 3)
        result = pipeline.step_admet_screening()
        assert len(result["admet"]) == 3

    def test_scores_in_range(self, pipeline):
        pipeline.step_peptide_generation("rpoB", 3)
        result = pipeline.step_admet_screening()
        for a in result["admet"]:
            assert 0 <= a["overall_score"] <= 1


class TestMolecularDynamics:
    def test_md_simulation(self, pipeline):
        pipeline.step_peptide_generation("rpoB", 2)
        pipeline.step_molecular_docking()
        result = pipeline.step_molecular_dynamics()
        assert "md_simulation" in result
        md = result["md_simulation"]
        assert md["nsteps"] == 1000
        assert md["peptide_binding_stable"] is True


class TestFullPipeline:
    def test_end_to_end(self, pipeline):
        results = pipeline.run(disease="tuberculosis", target="rpoB", num_peptides=3)
        assert "_meta" in results
        assert results["_meta"]["steps_completed"] == 7
        assert results["_meta"]["disease"] == "tuberculosis"

    def test_saves_results_file(self, pipeline, output_dir):
        pipeline.run(disease="tuberculosis", target="rpoB", num_peptides=2)
        path = pipeline.save_results()
        assert path.exists()
        with open(path) as f:
            data = json.load(f)
        assert "genome_analysis" in data
        assert "peptide_generation" in data

    def test_checkpoint_resume(self, tmp_path):
        output = str(tmp_path / "results")
        p1 = MDRDiscoveryPipeline(output_dir=output)
        p1.disease = "tuberculosis"
        p1.target = "rpoB"
        p1.step_genome_analysis()
        p1.step_compound_analysis()

        # New pipeline instance should skip completed steps
        p2 = MDRDiscoveryPipeline(output_dir=output)
        assert p2.checkpoint.is_done("genome_analysis")
        assert p2.checkpoint.is_done("compound_analysis")
        assert not p2.checkpoint.is_done("peptide_generation")
