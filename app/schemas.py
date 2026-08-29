from pydantic import BaseModel, EmailStr, ConfigDict


# User

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


# Category

class CategoryCreate(BaseModel):
    name: str


class CategoryResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


# Product

class ProductCreate(BaseModel):
    name: str
    description: str | None = None
    category_id: int


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None
    category_id: int

    model_config = ConfigDict(from_attributes=True)


# Location

class LocationCreate(BaseModel):
    name: str
    address: str | None = None


class LocationResponse(BaseModel):
    id: int
    name: str
    address: str | None

    model_config = ConfigDict(from_attributes=True)


# Inventory

class InventoryCreate(BaseModel):
    product_id: int
    location_id: int
    stock: int = 0


class InventoryResponse(BaseModel):
    id: int
    product_id: int
    location_id: int
    stock: int

    model_config = ConfigDict(from_attributes=True)

# Stock update

class StockUpdate(BaseModel):
    quantity: int