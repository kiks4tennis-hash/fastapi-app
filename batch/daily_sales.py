"""
daily_sales.py

This batch script calculates daily sales.
It is intended to be executed by a scheduler (cron, Airflow, etc).
"""

from datetime import date
from utils import calculate_total_sales

# Dummy order data (normally fetched from DB)
ORDERS = [
    {"product_id": 1, "quantity": 2},
    {"product_id": 2, "quantity": 5},
]


def main():
    today = date.today()
    total_sales = calculate_total_sales(ORDERS)

    # In real systems, this would be saved to a database
    print(f"[{today}] Total sales quantity: {total_sales}")


if __name__ == "__main__":
    main()
