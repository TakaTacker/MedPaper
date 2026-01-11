from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date, datetime
from uuid import UUID


class PaperBase(BaseModel):
    pubmed_id: Optional[str] = None
    doi: Optional[str] = None
    title_en: str
    title_ja: Optional[str] = None
    authors: Optional[str] = None
    journal: Optional[str] = None
    publication_date: Optional[date] = None
    abstract_en: Optional[str] = None
    abstract_ja: Optional[str] = None
    summary_ja: Optional[str] = None
    keywords: List[str] = []
    category: Optional[str] = None
    url: Optional[str] = None
    citation_count: int = 0


class PaperCreate(PaperBase):
    pass


class PaperUpdate(BaseModel):
    title_ja: Optional[str] = None
    abstract_ja: Optional[str] = None
    summary_ja: Optional[str] = None
    category: Optional[str] = None
    keywords: Optional[List[str]] = None


class PaperResponse(PaperBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaperSearchRequest(BaseModel):
    keyword: Optional[str] = None
    categories: Optional[List[str]] = None
    year_from: Optional[int] = None
    year_to: Optional[int] = None
    journals: Optional[List[str]] = None
    sort_by: str = "date"
    page: int = 1
    per_page: int = 20
