"""
Fetch product data from Rakuten Ichiba Item Search API.
"""

import requests
import os
from typing import List, Dict

RAKUTEN_API_URL = "https://app.rakuten.co.jp/services/api/IchibaItem/Search/20170706"
# APPLICATION_ID = "1093983379693875236"
APPLICATION_ID = os.getenv("RAKUTEN_APPLICATION_ID")

def fetch_products(keyword: str, hits: int = 5) -> List[Dict]:
    params = {
        "applicationId": APPLICATION_ID,
        "keyword": keyword,
        "hits": hits,
        "format": "json",
    }

    response = requests.get(RAKUTEN_API_URL, params=params)
    response.raise_for_status()

    items = response.json().get("Items", [])
    return [item["Item"] for item in items]