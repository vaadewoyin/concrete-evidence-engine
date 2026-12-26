import pytest
from datetime import datetime, UTC

from concrete_evidence.ingestion.persistence import (
    normalize_doi, load_records, save_records, merge_records,
)
from concrete_evidence.ingestion.models import PaperRecord


# Fixed, timezone-aware timestamp → reproducible, deterministic tests
FIXED_TS = datetime(2024, 1, 15, 9, 30, 0, tzinfo=UTC)


# DOI normalisation
def test_doi_normalisation_is_case_insensitive():
    lower = normalize_doi("10.1000/abc")
    upper = normalize_doi("10.1000/ABC")
    assert lower == upper == "10.1000/abc"


def test_doi_normalisation_rejects_missing_doi():
    assert normalize_doi("") is None


def test_doi_normalisation_rejects_whitespaces_doi():
    assert normalize_doi("  ") is None


# Persistence
def test_load_records_missing_file(tmp_path):
    missing = tmp_path / "false.txt"
    assert load_records(missing) == []


@pytest.fixture
def demo_paper():
    return PaperRecord(
        paper_id="p-2024-0101",
        provider_id="9734_abd",
        title="Mechanical Properties of Rice Husk Ash",
        authors=["Silva, R. V.", "de Brito, J.", "Dhiraj, N."],
        materials=["RHA"],
        discovered_at=FIXED_TS,
    )


def test_model_save_and_reload_roundtrip(tmp_path, demo_paper):
    save_path = tmp_path / "papers.jsonl"
    save_records([demo_paper], save_path)
    assert load_records(save_path) == [demo_paper]


def test_duplicates_merge():
    existing_rec = [PaperRecord(
        paper_id="p-2024-0101",
        provider_id="9734_abd",
        title="Mechanical Properties of Rice Husk Ash and Beans POD ASH",
        authors=["Silva, R. V.", "de Brito, J.", "Dhiraj, N."],
        materials=["RHA"],
        status="downloaded",           
        discovered_at=FIXED_TS,
    )]
    incoming_rec = [PaperRecord(
        paper_id="p-2024-0101",
        provider_id="9734_abd",
        title="Mechanical Properties of Rice Husk Ash and Beans POD ASH",
        authors=["Silva, R. V.", "de Brito, J.", "Dhiraj, N."],
        materials=["BPA"],
        status="discovered",           # fresh rediscovery
        discovered_at=FIXED_TS,
    )]

    # Snapshot before merging 
    original = existing_rec[0].model_copy(deep=True)

    merged_result = merge_records(existing_rec, incoming_rec)

    assert len(merged_result) == 1
    assert set(merged_result[0].materials) == {"RHA", "BPA"}
    assert merged_result[0].status == "downloaded"   # rediscovery must not undo download
    assert existing_rec[0] == original               # merge must not mutate its input