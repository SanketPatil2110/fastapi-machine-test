from sqlalchemy.orm import Session
from . import models

# ---------------- CATEGORY ----------------

def get_categories(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Category).offset(skip).limit(limit).all()


def create_category(db: Session, name: str):
    category = models.Category(name=name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def get_category(db: Session, category_id: int):
    return db.query(models.Category).filter(models.Category.id == category_id).first()


def update_category(db: Session, category_id: int, name: str):
    category = db.query(models.Category).filter(models.Category.id == category_id).first()
    if category:
        category.name = name
        db.commit()
        db.refresh(category)
    return category


def delete_category(db: Session, category_id: int):
    category = db.query(models.Category).filter(models.Category.id == category_id).first()
    if category:
        db.delete(category)
        db.commit()
    return category


# ---------------- PRODUCT ----------------

def get_products(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Product).offset(skip).limit(limit).all()


def create_product(db: Session, name: str, price: int, category_id: int):
    product = models.Product(
        name=name,
        price=price,
        category_id=category_id
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()


def update_product(db: Session, product_id: int, name: str, price: int, category_id: int):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()

    if product:
        product.name = name
        product.price = price
        product.category_id = category_id
        db.commit()
        db.refresh(product)

    return product


def delete_product(db: Session, product_id: int):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()

    if product:
        db.delete(product)
        db.commit()

    return product