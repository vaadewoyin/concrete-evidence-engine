"""Searches open-access papers from Semantic Scholar"""
import os
from datetime import datetime, UTC
from dotenv import load_dotenv
from semanticscholar import SemanticScholar
from concrete_evidence.ingestion.models import PaperRecord

def search_papers(query: str, year: str):
    """Search papers on semantic scholar."""
    # Load schematic scholar api key
    load_dotenv()
    s2_api_key = os.getenv('S2_API_KEY')
    if not s2_api_key:
        raise RuntimeError("S2_API_KEY not found in environment / .env")
    
    # S2 Client
    s2_client = SemanticScholar(api_key=s2_api_key)

    # Search paper
    results = s2_client.search_paper(
                            query=query,
                            publication_types=['JournalArticle'],
                            year=year,
                            open_access_pdf =True
                        )
    return results

def to_paper_record(paper, material: str) -> PaperRecord:
    """Convert a Semantic Scholar paper into an internal record."""

    external_ids = paper["externalIds"] or {}
    open_access_pdf = paper["openAccessPdf"] or {}
    authors = paper["authors"] or []

    return PaperRecord(
        paper_id=f"s2_{paper['paperId']}",
        provider_id=paper["paperId"],
        title=paper["title"],
        doi=external_ids.get("DOI"),
        year=paper["year"],
        authors=[author["name"] for author in authors],
        materials=[material],
        abstract=paper["abstract"],
        source_url=paper["url"],
        pdf_url=open_access_pdf.get("url"),
        license=open_access_pdf.get("license"),
        is_open_access=paper["isOpenAccess"],
        discovered_at=datetime.now(UTC),
    )