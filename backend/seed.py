from app.database import SessionLocal, engine
from sqlalchemy import text
import os

def seed_data():
    db = SessionLocal()
    from app import models
    models.Base.metadata.create_all(bind=engine)
    try:
        print("Seeding data...")
        from app.models import Product
        
        # Read SQL file manually to extract values (Quick hack for this assignment to keep using seed.sql source)
        # Ideally, we would use SQLAlchemy objects for seeding.
        # Let's parse the SQL simple INSERTs or just switch to python-based list here for safety.
        # Given the format, let's parse the lines.
        
        with open("seed.sql", "r") as f:
            content = f.read()
            # Clean up the insert statement
            value_part = content.split("VALUES")[1].strip().rstrip(';')
            # Split by ),( to get items roughly
            items = value_part.split("),\n(")
            
            for item in items:
                # remove parens
                item = item.replace('(', '').replace(')', '')
                parts = item.split(", '", 1) # Split by first comma+quote
                uuid_val = parts[0].strip("' ")
                rest = parts[1]
                
                parts2 = rest.split("', ", 1)
                name_val = parts2[0].strip()
                rest2 = parts2[1]
                
                parts3 = rest2.split(", '", 1)
                price_val = float(parts3[0].replace(',', '').strip())
                rest3 = parts3[1]
                
                parts4 = rest3.split("', '", 1)
                cat_val = parts4[0].strip()
                desc_val = parts4[1].rstrip("'")

                # Check if exists
                existing = db.query(Product).filter(Product.name == name_val).first()
                if not existing:
                    print(f"Adding {name_val}...")
                    new_product = Product(
                        uuid=uuid_val,
                        name=name_val,
                        price=price_val,
                        category=cat_val,
                        description=desc_val
                    )
                    db.add(new_product)
        
        db.commit()
        print("Seeding complete.")
    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
