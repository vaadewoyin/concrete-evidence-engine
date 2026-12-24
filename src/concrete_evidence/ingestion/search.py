"""Searches open-access papers from Semantic Scholar"""
import os
from dotenv import load_dotenv
from semanticscholar import SemanticScholar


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

