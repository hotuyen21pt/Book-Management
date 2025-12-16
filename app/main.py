from fastapi import FastAPI
import uvicorn

from app.api.endpoint import author, book, category
app=FastAPI(title="Book Management API")

#include
app.include_router(author.router,prefix="/authors",tags=["authors"])
app.include_router(book.router,prefix="/books",tags=["books"])
app.include_router(category.router,prefix="/categories",tags=["categories"])

from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Book Management"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    
