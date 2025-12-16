from pydantic import BaseModel
from typing import List,Optional

class CategoryBase(BaseModel):
    name: str
        
class CategoryCreate(CategoryBase):
    """Category create schema."""
    pass

class CategoryUpdate(BaseModel):
    """Category update schema."""
    name: Optional[str] = None
    
class CategoryInDBBase(CategoryBase):
    id: int
    class Config:
        from_attributes = True #có thể đọc được models
        
class CategoryResponse(CategoryInDBBase):
    """Category schema return for client."""
    pass