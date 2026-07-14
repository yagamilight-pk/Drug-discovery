"""
Tests for API clients.
"""

import sys
from pathlib import Path
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.api_clients import (
    fetch_uniprot_target,
    fetch_open_targets_association,
    fetch_chembl_compounds,
    fetch_pubmed_references
)


def test_fetch_uniprot_target():
    res = fetch_uniprot_target("rpoB", "Mycobacterium tuberculosis")
    assert "accession" in res
    assert "sequence" in res
    assert "protein_name" in res
    assert res["gene_name"] == "rpoB"


def test_fetch_open_targets_association():
    res = fetch_open_targets_association("rpoB", "tuberculosis")
    assert "disease_id" in res
    assert "association_score" in res
    assert isinstance(res["association_score"], float)


def test_fetch_chembl_compounds():
    res = fetch_chembl_compounds("Mycobacterium tuberculosis", limit=3)
    assert isinstance(res, list)
    assert len(res) > 0
    assert "smiles" in res[0]
    assert "chembl_id" in res[0]


def test_fetch_pubmed_references():
    res = fetch_pubmed_references("tuberculosis antimicrobial peptide", limit=3)
    assert isinstance(res, list)
    assert len(res) > 0
    assert "pmid" in res[0]
    assert "title" in res[0]
    assert "authors" in res[0]
