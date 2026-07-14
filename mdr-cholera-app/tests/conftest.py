import pytest
import requests
from typing import Any, Dict, Union

# Define mock databases
MOCK_RESPONSES = {
    "taxonomy": {
        "esearchresult": {
            "idlist": ["562"]
        }
    },
    "uniprot": {
        "results": [
            {
                "primaryAccession": "P0A8T7",
                "uniProtkbId": "RPOB_ECOLI",
                "proteinDescription": {
                    "recommendedName": {
                        "fullName": {
                            "value": "DNA-directed RNA polymerase subunit beta"
                        }
                    }
                },
                "genes": [
                    {
                        "geneName": {
                            "value": "rpoB"
                        }
                    }
                ],
                "sequence": {
                    "value": "MKKFQKIKKGLSLVASMVLASVAMPAYAQDITELGIVSLVDAIKALQSGQGELKAAMVEQIKAGKGKVKLAIKAGKAGKA" * 3
                }
            }
        ]
    },
    "opentargets": {
        "data": {
            "search": {
                "hits": [
                    {
                        "id": "EFO_0000222",
                        "name": "tuberculosis",
                        "score": 0.85
                    }
                ]
            }
        }
    },
    "chembl": {
        "activities": [
            {
                "molecule_chembl_id": "CHEMBL123456",
                "canonical_smiles": "CC(C)Cc1ccc(cc1)C(C)C(O)=O",
                "molecule_pref_name": "Ibuprofen analog",
                "assay_description": "In vitro activity",
                "standard_value": "12.5",
                "standard_units": "uM"
            }
        ]
    },
    "card": {
        "accession": "ARO:3000000"
    },
    "string": [
        {
            "preferredName_A": "rpoB",
            "preferredName_B": "rpoC",
            "score": 0.95
        }
    ],
    "lens": {
        "data": [
            {
                "lens_id": "US-1000000-A1",
                "title": "Mock Patent Title",
                "similarity_score": 0.88
            }
        ]
    },
    "rcsb_search": {
        "result_set": [
            {
                "identifier": "1PDB"
            }
        ]
    },
    "rcsb_download": "HEADER    MOCK PROTEIN DATA BANK FILE\nATOM      1  CA  ALA A   1      0.000   0.000   0.000  1.00  0.00",
    "reactome": {
        "results": [
            {
                "type": "Pathway",
                "dbId": 109581,
                "name": "Apoptosis",
                "species": ["Homo sapiens"]
            }
        ]
    },
    "kegg": "eco:b3987\trpoB, RNA polymerase beta subunit",
    "esm2": [
        {
            "evolutionary_score": 0.88,
            "entropy": 0.28
        }
    ],
    "crossref": {
        "message": {
            "items": [
                {
                    "DOI": "10.1101/123456",
                    "title": ["Mock Preprint Title"],
                    "author": [{"given": "John", "family": "Doe"}],
                    "publisher": "bioRxiv",
                    "created": {"date-parts": [[2026]]}
                }
            ]
        }
    },
    "clinical_trials": {
        "trials": [
            {
                "protocolSection": {
                    "identificationModule": {
                        "nctId": "NCT01234567",
                        "officialTitle": "Mock Clinical Trial"
                    },
                    "sponsorCollaboratorsModule": {
                        "leadSponsor": {"name": "Mock Sponsor"}
                    },
                    "statusModule": {
                        "overallStatus": "RECRUITING"
                    }
                }
            }
        ]
    }
}

class MockResponse:
    def __init__(self, json_data: Any, text_data: str = "", status_code: int = 200):
        self._json = json_data
        self.text = text_data
        self.status_code = status_code

    def json(self) -> Any:
        return self._json

    def raise_for_status(self) -> None:
        if self.status_code != 200:
            raise requests.exceptions.HTTPError(f"HTTP {self.status_code}")

@pytest.fixture(autouse=True)
def mock_network_requests(monkeypatch):
    """Intercept all network requests and return local mock data instantly."""
    
    def mock_get(url: str, *args, **kwargs) -> MockResponse:
        url_lower = url.lower()
        if "eutils.ncbi.nlm.nih.gov" in url_lower:
            if "db=taxonomy" in url_lower or "db=taxonomy" in kwargs.get("params", {}):
                return MockResponse(MOCK_RESPONSES["taxonomy"])
            return MockResponse(MOCK_RESPONSES["taxonomy"]) # fallback for search
        elif "uniprot.org" in url_lower:
            return MockResponse(MOCK_RESPONSES["uniprot"])
        elif "chembl" in url_lower:
            return MockResponse(MOCK_RESPONSES["chembl"])
        elif "card.mcmaster.ca" in url_lower:
            return MockResponse(MOCK_RESPONSES["card"])
        elif "string-db.org" in url_lower:
            return MockResponse(MOCK_RESPONSES["string"])
        elif "files.rcsb.org" in url_lower:
            return MockResponse(None, text_data=MOCK_RESPONSES["rcsb_download"])
        elif "reactome.org" in url_lower:
            return MockResponse(MOCK_RESPONSES["reactome"])
        elif "kegg.jp" in url_lower:
            return MockResponse(None, text_data=MOCK_RESPONSES["kegg"])
        elif "crossref.org" in url_lower:
            return MockResponse(MOCK_RESPONSES["crossref"])
        elif "clinicaltrials.gov" in url_lower:
            return MockResponse(MOCK_RESPONSES["clinical_trials"])
        
        return MockResponse({}, status_code=404)

    def mock_post(url: str, *args, **kwargs) -> MockResponse:
        url_lower = url.lower()
        if "opentargets" in url_lower:
            return MockResponse(MOCK_RESPONSES["opentargets"])
        elif "lens.org" in url_lower:
            return MockResponse(MOCK_RESPONSES["lens"])
        elif "search.rcsb.org" in url_lower:
            return MockResponse(MOCK_RESPONSES["rcsb_search"])
        elif "api-inference.huggingface.co" in url_lower:
            return MockResponse(MOCK_RESPONSES["esm2"])
        
        return MockResponse({}, status_code=404)

    monkeypatch.setattr(requests, "get", mock_get)
    monkeypatch.setattr(requests, "post", mock_post)

    # Also mock the retry sleep to 0 to make failures (if any) fast
    import time
    monkeypatch.setattr(time, "sleep", lambda x: None)
