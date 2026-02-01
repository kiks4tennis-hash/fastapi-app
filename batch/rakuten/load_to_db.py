"""
Insert Rakuten products into PostgreSQL.
"""

from sqlalchemy.orm import Session
from app.models.product import Product
from typing import List, Dict

def load_products(db: Session, products: List[Dict]) -> None:
    for p in products:
        # exists = db.query(Product).filter(
        #     Product.external_id == p["external_id"]
        # ).first()

        # if exists:
        #     continue  # idempotent

        db.add(Product(**p))

    db.commit()
