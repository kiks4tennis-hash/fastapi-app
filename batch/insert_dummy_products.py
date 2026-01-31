from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.models.product import Product
from app.db.database import DATABASE_URL

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def main():
    db = SessionLocal()

    products = [
        Product(name="Batch T-shirt", price=3000),
        Product(name="Batch Jacket", price=12000),
        Product(name="Batch Cap", price=2500),
    ]

    db.add_all(products)
    db.commit()
    db.close()

    print("✅ Dummy products inserted by batch")

if __name__ == "__main__":
    main()
