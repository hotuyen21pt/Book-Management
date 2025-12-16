
try:
    from app.schemas.author import AuthorCreate, AuthorUpdate
    from app.schemas.category import CategoryCreate, CategoryUpdate
    from app.schemas.book import BookCreate, BookUpdate
    from app.models.author import Author
    from app.models.category import Category
    from app.models.book import Book
    
    print("Successfully imported schemas and models.")
    
    # Test Author Schema
    try:
        author = AuthorCreate(name="Test Author", bio="Should fail")
        print("AuthorCreate with bio should have failed validation!")
    except Exception as e:
        print(f"Caught expected error for AuthorCreate with bio: {e}")

    author_valid = AuthorCreate(name="Test Author 2")
    print(f"Created valid author schema: {author_valid}")

    # Test Category Schema
    try:
        cat = CategoryCreate(name="Test Cat", description="Should fail")
        print("CategoryCreate with description should have failed validation!")
    except Exception as e:
        print(f"Caught expected error for CategoryCreate with description: {e}")

    cat_valid = CategoryCreate(name="Test Cat 2")
    print(f"Created valid category schema: {cat_valid}")
    
    # Test Book Schema
    try:
        book = BookCreate(title="T", publish_year=2023, author_id=1, category_id=1)
        print("BookCreate with publish_year should have failed validation!")
    except Exception as e:
        print(f"Caught expected error for BookCreate with publish_year: {e}")
        
    book_valid = BookCreate(title="Valid Book", author_id=1, category_id=1, goodreads_url="http://url")
    print(f"Created valid book schema: {book_valid}")
    
except ImportError as e:
    print(f"Import Error: {e}")
except Exception as e:
    print(f"Unexpected Error: {e}")
