from fastapi import APIRouter ,Depends,HTTPException,status
from typing import List
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.models.category import Category
from app.schemas.category import CategoryCreate,CategoryUpdate,CategoryResponse  
router=APIRouter()

@router.get("/",response_model=List[CategoryResponse])
def list_categories(
    skip: int=0,
    limit: int=100,
    db:Session=Depends(get_db)
):
    categories=db.query(Category).offset(skip).limit(limit).all()
    return categories

@router.get("/{category_id}",response_model=CategoryResponse)
def get_category(
    category_id:int,
    db:Session=Depends(get_db)
):
    category=db.query(Category).filter(Category.id==category_id).first()
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Category not found")
    return category


@router.post("/",response_model=CategoryResponse)
def create_category(
    category_in:CategoryCreate,
    db:Session=Depends(get_db)
):
    existing=db.query(Category).filter(Category.name==category_in.name).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Category already exists")
    
    category=Category(name=category_in.name)
    db.add(category)
    db.commit()
    db.refresh(category)#đồng bộ đối tượng python với csdl
    return category

@router.put("/{category_id}",response_model=CategoryResponse)
def update_category(
    category_id:int,
    category_in:CategoryUpdate,
    db:Session=Depends(get_db)
):
    existing=db.query(Category).filter(Category.id==category_id).first()
    if not existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Category not found")
    if category_in.name is not None:
        existing.name=category_in.name
    db.commit()
    db.refresh(existing)#đồng bộ đối tượng python với csdl
    return existing

@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    
    try:
        db.delete(category)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot delete category. Maybe they have books associated?")
        
    return {"message": "Category deleted successfully"}