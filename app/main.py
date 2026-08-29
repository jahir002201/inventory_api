from fastapi import FastAPI

from .database import Base, engine

from .routers import (
    auth,
    products,
    categories,
    locations,
    inventory
)


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Inventory Management API",
    description="Inventory management system built with FastAPI",
    version="1.0.0"
)


app.include_router(auth.router)
app.include_router(products.router)
app.include_router(categories.router)
app.include_router(locations.router)
app.include_router(inventory.router)


@app.get("/")
def root():
    return {
        "message": "Inventory Management API is running"
    }