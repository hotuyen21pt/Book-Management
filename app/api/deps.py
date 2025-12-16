from typing import Generator

from app.db.session import SessionLocal
def get_db() -> Generator:
    db=SessionLocal()
    try:
        yield db #cung cap session
    finally:
        db.close()