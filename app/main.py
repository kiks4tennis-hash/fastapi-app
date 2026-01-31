"""
main.py

This is the entry point of the FastAPI application.
It creates the FastAPI app instance and registers API routers.
"""

from fastapi import FastAPI

from app.api import products, orders, kpi

from app.db.database import engine
from app.db.base import Base

# Import all models so SQLAlchemy can detect them
from app.models import product, order, order_item

# Create tables (for local development only)
import time
from sqlalchemy.exc import OperationalError

print("🚀 Starting DB initialization")

for i in range(10):
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Tables created successfully")
        break
    except OperationalError as e:
        print(f"⏳ DB not ready yet ({i+1}/10). Retrying...")
        time.sleep(2)
else:
    raise RuntimeError("❌ Could not connect to DB")


# Create FastAPI application
app = FastAPI(title="EC Insight API")

# Register API routers
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(kpi.router)


@app.get("/")
def health_check():
    """
    Health check endpoint.
    Used to confirm the API server is running.
    """
    return {"status": "ok"}
