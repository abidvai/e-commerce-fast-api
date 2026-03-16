from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr


# ─── AUTH ────────────────────────────────────────

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: Optional[str] = None
    address: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    address: Optional[str] = None
    created_at: datetime

    class Config:
        orm_mode = True


# ─── PRODUCT ─────────────────────────────────────

class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    category: str
    stock: int
    image_url: Optional[str] = None

class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float
    category: str
    stock: int
    image_url: Optional[str] = None
    created_at: datetime

    class Config:
        orm_mode = True


# ─── ORDER ───────────────────────────────────────

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int

class OrderCreate(BaseModel):
    items: list[OrderItemCreate]

class OrderItemResponse(BaseModel):
    product_id: int
    quantity: int
    price: float

    class Config:
        orm_mode = True

class OrderResponse(BaseModel):
    id: int
    total_price: float
    status: str
    created_at: datetime
    items: list[OrderItemResponse]

    class Config:
        orm_mode = True


# ─── FAVOURITE ───────────────────────────────────

class FavouriteResponse(BaseModel):
    id: int
    product_id: int

    class Config:
        orm_mode = True


# ─── TOKEN ───────────────────────────────────────

class Token(BaseModel):
    access_token: str
    token_type: str