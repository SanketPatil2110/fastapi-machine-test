from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from .. import crud, schemas

router = APIRouter(prefix="/api/products", tags=["Products"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Pagination
@router.get("/")
def get_products(page: int = 1, db: Session = Depends(get_db)):
    limit = 5
    skip = (page - 1) * limit
    return crud.get_products(db, skip, limit)


# Create product
@router.post("/")
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(
        db,
        product.name,
        product.price,
        product.category_id
    )


# Get product by id
@router.get("/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    return crud.get_product(db, product_id)


# Update product
@router.put("/{product_id}")
def update_product(product_id: int, product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.update_product(
        db,
        product_id,
        product.name,
        product.price,
        product.category_id
    )


# Delete product
@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    return crud.delete_product(db, product_id)