from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import (
    Inventory,
    Product,
    Location
)
from ..schemas import (
    InventoryCreate,
    InventoryResponse,
    StockUpdate
)
from ..auth import get_current_user


router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


@router.post(
    "/",
    response_model=InventoryResponse
)
def create_inventory(
    data: InventoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    product = (
        db.query(Product)
        .filter(Product.id == data.product_id)
        .first()
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    location = (
        db.query(Location)
        .filter(Location.id == data.location_id)
        .first()
    )

    if not location:
        raise HTTPException(
            status_code=404,
            detail="Location not found"
        )

    existing = (
        db.query(Inventory)
        .filter(
            Inventory.product_id == data.product_id,
            Inventory.location_id == data.location_id
        )
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Inventory already exists for this product and location"
        )

    if data.stock < 0:
        raise HTTPException(
            status_code=400,
            detail="Stock cannot be negative"
        )

    inventory = Inventory(
        product_id=data.product_id,
        location_id=data.location_id,
        stock=data.stock
    )

    db.add(inventory)
    db.commit()
    db.refresh(inventory)

    return inventory


@router.get(
    "/",
    response_model=list[InventoryResponse]
)
def get_inventory(
    db: Session = Depends(get_db)
):
    return db.query(Inventory).all()


@router.get(
    "/{inventory_id}",
    response_model=InventoryResponse
)
def get_inventory_item(
    inventory_id: int,
    db: Session = Depends(get_db)
):
    inventory = (
        db.query(Inventory)
        .filter(Inventory.id == inventory_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory record not found"
        )

    return inventory


@router.patch(
    "/{inventory_id}/add-stock",
    response_model=InventoryResponse
)
def add_stock(
    inventory_id: int,
    data: StockUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    inventory = (
        db.query(Inventory)
        .filter(Inventory.id == inventory_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory record not found"
        )

    if data.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than zero"
        )

    inventory.stock += data.quantity

    db.commit()
    db.refresh(inventory)

    return inventory


@router.patch(
    "/{inventory_id}/remove-stock",
    response_model=InventoryResponse
)
def remove_stock(
    inventory_id: int,
    data: StockUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    inventory = (
        db.query(Inventory)
        .filter(Inventory.id == inventory_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory record not found"
        )

    if data.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than zero"
        )

    if inventory.stock < data.quantity:
        raise HTTPException(
            status_code=400,
            detail="Not enough stock available"
        )

    inventory.stock -= data.quantity

    db.commit()
    db.refresh(inventory)

    return inventory