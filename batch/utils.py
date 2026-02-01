"""
utils.py

Utility functions for batch processing.
"""

# def calculate_total_sales(orders):
#     """
#     Calculate total quantity from order list.
#     """
#     return sum(order["quantity"] for order in orders)


"""
Common utilities for batch jobs.
Creates DB session using SQLAlchemy.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
