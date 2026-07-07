from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from fastapi_auth import authenticate_user, create_access_token, get_current_user
from fastapi_crud import (
    create_order,
    create_user,
    delete_order,
    get_order_by_id,
    get_orders,
    get_user_by_username,
    update_order_status,
)
from fastapi_database import Base, engine, get_db
from fastapi_models import User
from fastapi_schemas import (
    OrderCreate,
    OrderOut,
    OrderUpdateStatus,
    Token,
    UserCreate,
    UserOut,
)
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Orders API",
    description="API de entrenamiento para gestión de órdenes con FastAPI.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


DbDependency = Annotated[Session, Depends(get_db)]
CurrentUserDependency = Annotated[User, Depends(get_current_user)]


@app.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register_user(user_data: UserCreate, db: DbDependency) -> User:
    existing_user = get_user_by_username(db, user_data.username)

    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El usuario ya existe.",
        )

    return create_user(db, user_data)


@app.post("/login", response_model=Token)
def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: DbDependency,
) -> Token:
    user = authenticate_user(db, form_data.username, form_data.password)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": user.username})

    return Token(
        access_token=access_token,
        token_type="bearer",
    )


@app.post("/orders", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def create_order_endpoint(
    order_data: OrderCreate,
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> OrderOut:
    order = create_order(db, order_data, current_user.id)
    return OrderOut.model_validate(order)


@app.get("/orders", response_model=list[OrderOut])
def get_orders_endpoint(
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> list[OrderOut]:
    orders = get_orders(db, current_user.id)
    return [OrderOut.model_validate(order) for order in orders]


@app.get("/orders/{order_id}", response_model=OrderOut)
def get_order_endpoint(
    order_id: int,
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> OrderOut:
    order = get_order_by_id(db, order_id, current_user.id)

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Orden no encontrada.",
        )

    return OrderOut.model_validate(order)


@app.patch("/orders/{order_id}", response_model=OrderOut)
def update_order_status_endpoint(
    order_id: int,
    status_data: OrderUpdateStatus,
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> OrderOut:
    order = update_order_status(
        db,
        order_id,
        status_data.status,
        current_user.id,
    )

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Orden no encontrada.",
        )

    return OrderOut.model_validate(order)


@app.delete("/orders/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order_endpoint(
    order_id: int,
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> None:
    deleted = delete_order(db, order_id, current_user.id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Orden no encontrada.",
        )
