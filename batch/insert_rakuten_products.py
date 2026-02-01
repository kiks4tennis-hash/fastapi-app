"""
Batch entry point.
Fetch products from Rakuten API and store them in DB.
"""

from batch.utils import SessionLocal
from batch.rakuten.fetch_products import fetch_products
from batch.rakuten.transform import transform_products
from batch.rakuten.load_to_db import load_products

def main():
    db = SessionLocal()

    raw_items = fetch_products(keyword="スニーカー", hits=5)
    products = transform_products(raw_items)
    load_products(db, products)

    db.close()
    print("✅ Rakuten products inserted successfully")

if __name__ == "__main__":
    main()
