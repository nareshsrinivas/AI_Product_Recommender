from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import crud, models, schemas, database, gemini_client

# Create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Product Recommendation System")

@app.get("/products", response_model=List[schemas.Product])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    products = crud.get_products(db, skip=skip, limit=limit)
    return products

@app.post("/recommendations", response_model=List[schemas.Product])
def get_recommendations(request: schemas.RecommendationRequest, db: Session = Depends(database.get_db)):
    # 1. Fetch all products (context for AI)
    products = crud.get_products(db)
    
    if not products:
        return []

    # 2. Get recommended IDs from Gemini
    recommended_ids = gemini_client.get_recommendations(request.preference, products)
    
    if not recommended_ids:
        return []

    # 3. Fetch full product details for recommended IDs
    recommended_products = crud.get_products_by_ids(db, recommended_ids)
    
    return recommended_products
