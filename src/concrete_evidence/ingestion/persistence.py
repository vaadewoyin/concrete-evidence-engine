import re
import json
import os
import tempfile
from pathlib import Path
from concrete_evidence.ingestion.models import PaperRecord

def normalize_doi(doi: str | None) -> str | None:

    prefixes = ("https://doi.org/", "http://doi.org/",
                "https://dx.doi.org/", "http://dx.doi.org/")
    
    if not doi:
            return None
    doi = doi.strip()
    if doi == "":
         return None
    doi = doi.lower()
    for prefix in prefixes:
        doi = doi.removeprefix(prefix)
    return doi or None


def load_records(path: Path) -> list[PaperRecord]:
    records = []

    if not path.exists():
        return records

    with path.open(encoding="utf-8") as f:
        for line in f:
            record = PaperRecord.model_validate_json(line)
            records.append(record)

    return records


def merge_records(
    existing: list[PaperRecord],
    incoming: list[PaperRecord],
) -> list[PaperRecord]:

    merged = [record.model_copy(deep=True) for record in existing]

    for new_record in incoming:
        new_doi = normalize_doi(new_record.doi)

        for old_record in merged:
            old_doi = normalize_doi(old_record.doi)

            same_doi = (
                new_doi is not None
                and new_doi == old_doi
            )

            same_provider = (
                new_record.provider_id == old_record.provider_id
            )

            if same_doi or same_provider:
                old_record.materials = sorted(
                    set(old_record.materials + new_record.materials)
                )

                if old_doi is None and new_doi is not None:
                    old_record.doi = new_doi

                break

        else:
            merged.append(new_record.model_copy(deep=True))

    return merged


def save_records(
    records: list[PaperRecord],
    path: Path,
) -> None:
    """Safely persist paper records to a JSONL manifest."""

    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            delete=False,
        ) as f:
            temp_path = Path(f.name)

            for record in records:
                f.write(record.model_dump_json() + "\n")

            f.flush()
            os.fsync(f.fileno())

        os.replace(temp_path, path)

    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)