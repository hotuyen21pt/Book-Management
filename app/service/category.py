from sqlalchemy.orm import Session
from app.models.category import Category

def insert_categories(db: Session, genres: list[str]):
    rows=db.query(Category.name).all()
    existing_categories=set()
    for row in rows:
        existing_categories.add(row.name)
    
    new_categories=[]
    for g in genres:
        if g not in existing_categories:
            new_categories.append(Category(name=g))

    db.add_all(new_categories)
    db.commit()
