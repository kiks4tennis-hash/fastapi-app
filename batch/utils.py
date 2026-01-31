"""
utils.py

Utility functions for batch processing.
"""

def calculate_total_sales(orders):
    """
    Calculate total quantity from order list.
    """
    return sum(order["quantity"] for order in orders)
