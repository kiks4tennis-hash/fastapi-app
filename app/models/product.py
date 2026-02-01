"""
Product model.

Represents products sold in the EC platform.
"""

from sqlalchemy import Column, Integer, String, Numeric, DateTime
from app.db.base import Base
from sqlalchemy.sql import func

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Numeric, nullable=False)
    external_id = Column(Numeric, nullable=False, unique=True)
    source = Column(String, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )