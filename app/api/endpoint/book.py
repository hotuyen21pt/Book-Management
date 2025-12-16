from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate, BookResponse
from app.core.config import Settings
from pydantic import BaseModel
import google.generativeai as genai
# from google.generativeai as genai

settings = Settings()
router = APIRouter()

@router.get("/", response_model=List[BookResponse])
def list_books(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    books = db.query(Book).offset(skip).limit(limit).all()
    return books

@router.get("/{book_id}", response_model=BookResponse)
def get_book(
    book_id: int,
    db: Session = Depends(get_db)
):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book

from app.models.category import Category

@router.post("/", response_model=BookResponse)
def create_book(
    book_in: BookCreate,
    db: Session = Depends(get_db)
):
    book = Book(
        title=book_in.title,
        description=book_in.description,
        author_id=book_in.author_id,
        goodreads_url=book_in.goodreads_url
    )
    
    if book_in.category_ids:
        categories = db.query(Category).filter(Category.id.in_(book_in.category_ids)).all()
        if len(categories) != len(book_in.category_ids):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="One or more categories not found")
        book.categories = categories
        
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

@router.put("/{book_id}", response_model=BookResponse)
def update_book(
    book_id: int,
    book_in: BookUpdate,
    db: Session = Depends(get_db)
):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    
    # Update fields if provided
    if book_in.title is not None:
        book.title = book_in.title
    if book_in.description is not None:
        book.description = book_in.description
    if book_in.author_id is not None:
        book.author_id = book_in.author_id
    if book_in.goodreads_url is not None:
        book.goodreads_url = book_in.goodreads_url
    
    if book_in.category_ids is not None:
        categories = db.query(Category).filter(Category.id.in_(book_in.category_ids)).all()
        if len(categories) != len(book_in.category_ids):
             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="One or more categories not found")
        book.categories = categories
        
    db.commit()
    db.refresh(book)
    return book

@router.delete("/{book_id}")
def delete_book(
    book_id: int,
    db: Session = Depends(get_db)
):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    
    db.delete(book)
    db.commit()
    return {"message": "Book deleted successfully"}

from pydantic import BaseModel

class PromptRequest(BaseModel):
    prompt: str

@router.post("/recommend_books_by_gemini")
def recommend_books_by_gemini(request: PromptRequest):
    genai.configure(api_key=settings.GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-2.0-flash")

    full_prompt = request.prompt + " kèm theo link goodreads của từng cuốn sách."

    # Gọi API đúng cú pháp
    response = model.generate_content(full_prompt)
    # Lấy text output
    text_output = getattr(response, "output_text", None)
    if not text_output and hasattr(response, "generations"):
        text_output = "\n".join([gen.text for gen in response.generations])

    recommendations = [line.strip() for line in text_output.split("\n") if line.strip()]
    return {"recommendations": recommendations}


import requests
import os
HF_TOKEN = os.getenv("HF_TOKEN")
API_URL = settings.API_URL
if not HF_TOKEN:
    raise ValueError("Please set HF_TOKEN environment variable")

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}

class ChatRequest(BaseModel):
    prompt: str
    model: str = "meta-llama/Llama-3.1-8B-Instruct"
    max_new_tokens: int = 150
    temperature: float = 0.7

def query_hf(payload: dict):
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.text)
    return response.json()

@router.post("/chat")
def chat(request: ChatRequest):
    payload = {
        "model": request.model,
        "messages": [
            {"role": "user", "content": request.prompt}
        ],
        "max_new_tokens": request.max_new_tokens,
        "temperature": request.temperature
    }

    try:
        response = query_hf(payload)
        # Lấy text output
        message = response["choices"][0]["message"]["content"]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {"response": message}
