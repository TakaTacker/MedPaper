from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class UserLibraryBase(BaseModel):
    folder: Optional[str] = None
    tags: List[str] = []
    memo: Optional[str] = None
    is_favorite: bool = False


class UserLibraryCreate(UserLibraryBase):
    paper_id: UUID


class UserLibraryUpdate(BaseModel):
    folder: Optional[str] = None
    tags: Optional[List[str]] = None
    memo: Optional[str] = None
    is_favorite: Optional[bool] = None


class UserLibraryResponse(UserLibraryBase):
    id: UUID
    user_id: UUID
    paper_id: UUID
    saved_at: datetime

    class Config:
        from_attributes = True
