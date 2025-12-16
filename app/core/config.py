from pydantic import BaseModel

class Settings(BaseModel):
    PROJECT_NAME: str = "Book Management"
    VERSION: str = "1.0.0"
    SQLALCHEMY_DATABASE_URL: str ="postgresql+psycopg2://postgres:21022004a@localhost:5432/book_management"
    # SQLALCHEMY_DATABASE_URL: str ="postgresql+psycopg2://postgres:21022004a@postgres_container:5432/book_management"
    GEMINI_API_KEY: str="AIzaSyDSp2Oxf43ttNeZWIqNwCzVxdQ719FEoaY"
    HF_TOKEN: str
    API_URL: str
