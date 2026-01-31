"""
Products API module.

This module provides endpoints related to products in the EC system.
Currently, it supports retrieving a list of products.

Responsibilities:
- Receive HTTP requests
- Interact with the database via SQLAlchemy
- Return validated responses using Pydantic schemas
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db # Import database session dependency
from app.models.product import Product # Import SQLAlchemy model
from app.schemas.product import ProductResponse # Import Pydantic schema


# Create API router for product-related endpoints
router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.get("/", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    """
    Get all products.

    - Fetches all product records from the database
    - Returns them as a list of ProductResponse objects
    """

    # Query all products from the database
    products = db.query(Product).all()

    # Return product list (FastAPI automatically converts ORM objects)
    return products