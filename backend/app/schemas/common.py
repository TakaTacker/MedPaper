from pydantic import BaseModel
from typing import TypeVar, Generic, List

T = TypeVar('T')


class PaginatedResponse(BaseModel, Generic[T]):
    data: List[T]
    total: int
    page: int
    per_page: int
    total_pages: int
