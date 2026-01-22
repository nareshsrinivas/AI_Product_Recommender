from pydantic import BaseModel
from typing import Optional

class ProductBase(BaseModel):
    name: str
    price: float
    category: str
    description: str

class Product(ProductBase):
    id: int
    uuid: str

    class Config:
        from_attributes = True

class RecommendationRequest(BaseModel):
    preference: str
