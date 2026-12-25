from datetime import datetime, UTC
from pydantic import BaseModel


class PaperRecord(BaseModel):
        paper_id: str
        provider_id: str
        title: str
        doi: str|None = None
        year: int|None = None
        authors: list[str]
        materials: list[str]
        abstract: str|None = None
        source_url: str|None = None
        pdf_url: str|None = None
        license: str|None = None
        is_open_access: bool|None = None
        reason: str|None = None
        discovered_at: datetime = datetime.now(UTC)
        rights_status: str = "pending"
        status: str = "discovered"