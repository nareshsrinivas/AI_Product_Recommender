from sqlalchemy import Column, Integer, String, Float, Text
from .database import Base
import uuid

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, unique=True, index=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, index=True)
    price = Column(Float)
    category = Column(String, index=True)
    description = Column(Text)
