"""
Pydantic schemas for Product API.
"""

from pydantic import BaseModel

class ProductBase(BaseModel):
    name: str
    price: float

class ProductResponse(ProductBase):
    id: int

    class Config:
        orm_mode = True