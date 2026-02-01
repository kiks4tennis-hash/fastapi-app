"""
Pydantic schemas for Product API.
"""


from pydantic import BaseModel
from datetime import datetime


class ProductBase(BaseModel):
    """
    Client sent product data.
    """
    name: str
    price: float
    external_id: float
    source: str
    
class ProductResponse(ProductBase):
    """
    API response data.
    """
    id: int
    created_at: datetime

    class Config:
        orm_mode = True