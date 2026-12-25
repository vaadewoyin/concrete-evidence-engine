"""Download authorised research PDFs."""

import hashlib
import os
import tempfile
from pathlib import Path

import requests

from concrete_evidence.ingestion.models import PaperRecord


MAX_PDF_SIZE = 50 * 1024 * 1024


def download_pdf(
    record: PaperRecord,
    output_dir: Path,
) -> PaperRecord:
    """Download and perform basic validation of a PDF."""

    updated = record.model_copy(deep=True)

    if updated.status != "screened":
        return updated

    if updated.rights_status != "approved":
        updated.reason = "Download rights not verified"
        return updated

    if not updated.pdf_url:
        updated.status = "download_failed"
        updated.reason = "PDF URL unavailable"
        return updated

    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / f"{updated.paper_id}.pdf"
    temp_path = None

    try:
        with requests.get(
            updated.pdf_url,
            stream=True,
            timeout=(10, 60),
            allow_redirects=True,
        ) as response:

            response.raise_for_status()

            with tempfile.NamedTemporaryFile(
                mode="wb",
                dir=output_dir,
                delete=False,
            ) as f:

                temp_path = Path(f.name)
                total_bytes = 0

                for chunk in response.iter_content(
                    chunk_size=8192
                ):
                    if not chunk:
                        continue

                    total_bytes += len(chunk)

                    if total_bytes > MAX_PDF_SIZE:
                        raise ValueError(
                            "PDF exceeds maximum allowed size"
                        )

                    f.write(chunk)

        with temp_path.open("rb") as f:
            header = f.read(5)

        if header != b"%PDF-":
            raise ValueError(
                "Downloaded content is not a PDF"
            )

        os.replace(temp_path, destination)

        updated.status = "downloaded"
        updated.reason = None

    except (requests.RequestException, OSError, ValueError) as exc:
        updated.status = "download_failed"
        updated.reason = str(exc)

    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)

    return updated


def calculate_sha256(path: Path) -> str:
    """Calculate a file's SHA-256 fingerprint."""

    hasher = hashlib.sha256()

    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            hasher.update(chunk)

    return hasher.hexdigest()