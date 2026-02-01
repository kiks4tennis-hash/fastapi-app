"""
Transform Rakuten API response into DB-friendly format.
"""
from typing import List, Dict

def transform_products(items: List[Dict]) -> List[Dict]:
    products = []

    for item in items:
        products.append({
            "name": item["itemName"],
            "price": item["itemPrice"],
            "external_id": int(item["itemCode"].split(":")[-1]),
            "source": "rakuten",
        })

    return products
