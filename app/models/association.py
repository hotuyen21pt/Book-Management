# app/models/association.py
from sqlalchemy import Table, Column, ForeignKey
from app.db.base import Base

book_categories = Table(
    "book_categories",
    Base.metadata,
    Column("book_id", ForeignKey("books.id"), primary_key=True),
    Column("category_id", ForeignKey("categories.id"), primary_key=True),
)
