from typing import Annotated

from app.api.schemas import OrderCreate, OrderOut, Token, UserCreate, UserOut
from app.application.order_service import (
    create_order,
    create_user,
    delete_order,
    get_order_by_id,
    get_orders_by_user,
    get_user_by_username,
    pay_order,
)
from app.infrastructure.database import get_db
from app.infrastructure.models import OrderModel, UserModel
from app.security.auth import authenticate_user, create_access_token, get_current_user
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

router = APIRouter()

DbDependency = Annotated[Session, Depends(get_db)]
CurrentUserDependency = Annotated[UserModel, Depends(get_current_user)]


@router.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok", "project": "final-orders"}


@router.post(
    "/users",
    response_model=UserOut,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    user_data: UserCreate,
    db: DbDependency,
) -> UserModel:
    existing_user = get_user_by_username(db, user_data.username)

    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El usuario ya existe",
        )

    return create_user(db, user_data)


@router.post("/login", response_model=Token)
def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: DbDependency,
) -> dict[str, str]:
    user = authenticate_user(
        db=db,
        username=form_data.username,
        password=form_data.password,
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token({"sub": user.username})

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }


@router.post(
    "/orders",
    response_model=OrderOut,
    status_code=status.HTTP_201_CREATED,
)
def create_user_order(
    order_data: OrderCreate,
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> OrderModel:
    return create_order(
        db=db,
        order_data=order_data,
        user_id=current_user.id,
    )


@router.get("/orders", response_model=list[OrderOut])
def list_user_orders(
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> list[OrderModel]:
    return get_orders_by_user(db, current_user.id)


@router.get("/orders/{order_id}", response_model=OrderOut)
def get_user_order(
    order_id: int,
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> OrderModel:
    order = get_order_by_id(
        db=db,
        order_id=order_id,
        user_id=current_user.id,
    )

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Orden no encontrada",
        )

    return order


@router.patch("/orders/{order_id}/pay", response_model=OrderOut)
def pay_user_order(
    order_id: int,
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> OrderModel:
    order = get_order_by_id(
        db=db,
        order_id=order_id,
        user_id=current_user.id,
    )

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Orden no encontrada",
        )

    try:
        return pay_order(db, order)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error


@router.delete(
    "/orders/{order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_user_order(
    order_id: int,
    db: DbDependency,
    current_user: CurrentUserDependency,
) -> None:
    order = get_order_by_id(
        db=db,
        order_id=order_id,
        user_id=current_user.id,
    )

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Orden no encontrada",
        )

    delete_order(db, order)
