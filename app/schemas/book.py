from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class BookBase(BaseModel):
    title: str
    description: Optional[str] = None
    author_id: int
    goodreads_url: Optional[str] = None

class BookCreate(BookBase):
    category_ids: Optional[List[int]] = []

class BookUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    author_id: Optional[int] = None
    goodreads_url: Optional[str] = None
    category_ids: Optional[List[int]] = None

class BookInDBBase(BookBase):
    id: int
    average_rating: Optional[float] = None
    ratings_count: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class BookResponse(BookInDBBase):
    pass