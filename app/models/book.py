from sqlalchemy import Column, Integer, String,Text, ForeignKey,DateTime,Float,Table
from app.db.base import Base
from sqlalchemy.orm import relationship
from sqlalchemy import func
from app.models.association import book_categories

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False,index=True)
    description = Column(Text, nullable=True)
    average_rating = Column(Float, nullable=True)
    ratings_count = Column(Integer, nullable=True)
    goodreads_url = Column(String(500), nullable=True)

    author_id = Column(Integer,ForeignKey("authors.id",ondelete="RESTRICT"),nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(),nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),onupdate=func.now(),nullable=False)
    #relationships
    author = relationship("Author", back_populates="books") 
    categories = relationship("Category",secondary=book_categories, back_populates="books")