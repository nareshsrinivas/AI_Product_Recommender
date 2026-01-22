from app import gemini_client, schemas
from app.database import SessionLocal
from app import crud

def test_gemini():
    db = SessionLocal()
    products = crud.get_products(db)
    db.close()

    print(f"Testing with {len(products)} products...")
    
    preference = "I want iphone"
    print(f"Preference: {preference}")
    
    try:
        recommendations = gemini_client.get_recommendations(preference, products)
        print(f"Recommendations: {recommendations}")
    except Exception as e:
        print(f"Test Failed: {e}")

if __name__ == "__main__":
    test_gemini()
