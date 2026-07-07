from pydantic import BaseModel, Field


class Token(BaseModel):
    access_token: str
    token_type: str


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=100)
    password: str = Field(min_length=6, max_length=100)


class UserOut(BaseModel):
    id: int
    username: str

    model_config = {"from_attributes": True}


class OrderItemCreate(BaseModel):
    product_name: str = Field(min_length=1, max_length=150)
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


class OrderItemOut(BaseModel):
    id: int
    product_name: str
    quantity: int
    unit_price: float

    model_config = {"from_attributes": True}


class OrderCreate(BaseModel):
    status: str = Field(min_length=1, max_length=50)
    items: list[OrderItemCreate] = Field(min_length=1)


class OrderUpdateStatus(BaseModel):
    status: str = Field(min_length=1, max_length=50)


class OrderOut(BaseModel):
    id: int
    status: str
    total: float
    user_id: int
    items: list[OrderItemOut]

    model_config = {"from_attributes": True}
