from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr


class OrderItemCreate(BaseModel):
    product_name: str = Field(min_length=1, max_length=150)
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


class OrderCreate(BaseModel):
    user_id: int = Field(gt=0)
    status: str = Field(min_length=1, max_length=50)
    items: list[OrderItemCreate] = Field(min_length=1)
