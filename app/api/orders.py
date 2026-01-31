"""
orders.py

This module handles order-related API endpoints.
"""

from fastapi import APIRouter
from datetime import datetime


router = APIRouter()

# Dummy order data
ORDERS = []


@router.post("/")
def create_order(product_id: int, quantity: int):
    """
    Create a new order.
    """
    order = {
        "product_id": product_id,
        "quantity": quantity,
        "ordered_at": datetime.utcnow()
    }
    ORDERS.append(order)
    return {"message": "Order created", "order": order}


@router.get("/")
def list_orders():
    """
    Get all orders.
    """
    return ORDERS
