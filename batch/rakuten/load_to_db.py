"""
Insert Rakuten products into PostgreSQL.
"""

from sqlalchemy.orm import Session
from app.models.product import Product

def load_products(db: Session, products: list[dict]) -> None:
    for p in products:
        exists = db.query(Product).filter(
            Product.external_id == p["external_id"]
        ).first()

        if exists:
            continue  # idempotent

        db.add(Product(**p))

    db.commit()
