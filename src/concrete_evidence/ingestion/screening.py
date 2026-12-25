"""Preliminary screening of discovered research papers."""

import re

from concrete_evidence.ingestion.models import PaperRecord


def screen_record(record: PaperRecord) -> PaperRecord:
    """Screen a paper using available metadata."""

    screened = record.model_copy(deep=True)

    # Do not reset previously processed records.
    if screened.status != "discovered":
        return screened

    if screened.year is None:
        screened.status = "needs_review"
        screened.reason = "Publication year unavailable"
        return screened

    if screened.year < 2020:
        screened.status = "excluded"
        screened.reason = "Published before 2020"
        return screened

    text = (
        screened.title + " " + (screened.abstract or "")
    ).lower()

    if not re.search(r"\bconcrete\b", text):
        screened.status = "needs_review"
        screened.reason = "Concrete relevance unclear"
        return screened

    if not screened.pdf_url:
        screened.status = "needs_review"
        screened.reason = "PDF URL unavailable"
        return screened

    screened.status = "screened"
    screened.reason = None

    return screened