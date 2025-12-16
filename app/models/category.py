from sqlalchemy import Column, Integer, String,Text, ForeignKey,Table
from app.db.base import Base
from sqlalchemy.orm import relationship
from app.models.association import book_categories


class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False,unique=True,index=True)
    #relationships
    books = relationship("Book",secondary=book_categories, back_populates="categories")