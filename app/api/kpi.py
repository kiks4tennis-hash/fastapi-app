"""
kpi.py

This module provides KPI (Key Performance Indicator) endpoints.
"""

from fastapi import APIRouter
from app.api.orders import ORDERS

router = APIRouter()


@router.get("/sales")
def total_sales():
    """
    Calculate total sales count.
    """
    total_quantity = sum(order["quantity"] for order in ORDERS)
    return {"total_sales_quantity": total_quantity}
