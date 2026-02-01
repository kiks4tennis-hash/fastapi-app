"""
Transform Rakuten API response into DB-friendly format.
"""

def transform_products(items: list[dict]) -> list[dict]:
    products = []

    for item in items:
        products.append({
            "name": item["itemName"],
            "price": item["itemPrice"],
            "external_id": int(item["itemCode"].split(":")[-1]),
            "source": "rakuten",
        })

    return products
