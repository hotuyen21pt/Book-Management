from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.models.author import Author
from app.schemas.author import AuthorCreate, AuthorUpdate, AuthorResponse

router = APIRouter()

@router.get("/", response_model=List[AuthorResponse])
def list_authors(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    authors = db.query(Author).offset(skip).limit(limit).all()
    return authors

@router.get("/{author_id}", response_model=AuthorResponse)
def get_author(
    author_id: int,
    db: Session = Depends(get_db)
):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Author not found")
    return author

@router.post("/", response_model=AuthorResponse)
def create_author(
    author_in: AuthorCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Author).filter(Author.name == author_in.name).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Author already exists")
    
    author = Author(name=author_in.name)
    db.add(author)
    db.commit()
    db.refresh(author)
    return author

@router.put("/{author_id}", response_model=AuthorResponse)
def update_author(
    author_id: int,
    author_in: AuthorUpdate,
    db: Session = Depends(get_db)
):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Author not found")
    
    if author_in.name:
        existing = db.query(Author).filter(Author.name == author_in.name).first()
        if existing and existing.id != author_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Author with this name already exists")
        author.name = author_in.name
            
    db.commit()
    db.refresh(author)
    return author

@router.delete("/{author_id}")
def delete_author(
    author_id: int,
    db: Session = Depends(get_db)
):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Author not found")
    
    # Check if author has books before deleting? 
    # The models have strict foreign key constraints (RESTRICT), so the DB will likely complain if we try to delete an author with books.
    # Handling properly:
    try:
        db.delete(author)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot delete author. Maybe they have books associated?")
        
    return {"message": "Author deleted successfully"}