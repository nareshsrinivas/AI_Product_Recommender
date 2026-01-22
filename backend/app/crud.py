from sqlalchemy.orm import Session
from . import models
from typing import List

def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Product).offset(skip).limit(limit).all()

def get_products_by_ids(db: Session, product_ids: List[int]):
    return db.query(models.Product).filter(models.Product.id.in_(product_ids)).all()
