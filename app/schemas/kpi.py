"""
Schemas for KPI responses.
"""

from pydantic import BaseModel
from datetime import date

class DailySalesKPI(BaseModel):
    date: date
    total_sales: float
    order_count: int
