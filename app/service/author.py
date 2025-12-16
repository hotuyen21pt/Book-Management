from sqlalchemy.orm import Session
from app.models.author import Author

def insert_authors(db: Session, authors: list[str]):
    rows=db.query(Author.name).all()
    existing_authors=set()
    for row in rows:
        existing_authors.add(row.name)
    
    new_authors=[]
    for g in authors:
        if g not in existing_authors:
            new_authors.append(Author(name=g))

    db.add_all(new_authors)
    db.commit()
