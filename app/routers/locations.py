from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Location
from ..schemas import (
    LocationCreate,
    LocationResponse
)
from ..auth import get_current_user


router = APIRouter(
    prefix="/locations",
    tags=["Locations"]
)


@router.post(
    "/",
    response_model=LocationResponse
)
def create_location(
    data: LocationCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    location = Location(
        name=data.name,
        address=data.address
    )

    db.add(location)
    db.commit()
    db.refresh(location)

    return location


@router.get(
    "/",
    response_model=list[LocationResponse]
)
def get_locations(
    db: Session = Depends(get_db)
):
    return db.query(Location).all()


@router.get(
    "/{location_id}",
    response_model=LocationResponse
)
def get_location(
    location_id: int,
    db: Session = Depends(get_db)
):
    location = (
        db.query(Location)
        .filter(Location.id == location_id)
        .first()
    )

    if not location:
        raise HTTPException(
            status_code=404,
            detail="Location not found"
        )

    return location