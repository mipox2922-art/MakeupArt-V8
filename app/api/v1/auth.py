from __future__ import annotations

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.api.deps import get_current_active_user
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    is_refresh_token,
)
from app.crud.crud_salon import create_salon
from app.crud.crud_user import (
    authenticate_user,
    create_owner_user,
    get_user,
    get_user_by_email,
)
from app.db.session import get_db
from app.schemas.auth import (
    RefreshRequest,
    RegisterRequest,
    RegisterResponse,
    Token,
)
from app.schemas.salon import SalonCreate
from app.schemas.user import UserOut

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    register_in: RegisterRequest,
    db: Annotated[Session, Depends(get_db)],
) -> RegisterResponse:
    """
    Register a new salon and its owner.
    """
    if get_user_by_email(db, register_in.email):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    try:
        salon = create_salon(
            db,
            SalonCreate(
                name=register_in.salon_name,
                phone=register_in.phone,
                email=register_in.email,
            ),
        )

        user = create_owner_user(
            db,
            register_in,
            salon.id,
        )

        db.commit()

        return RegisterResponse(
            salon=salon,
            user=user,
        )

    except Exception:
        db.rollback()
        raise


@router.post("/login", response_model=Token)
def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)],
) -> Token:
    """
    Authenticate a user.
    """
    user = authenticate_user(
        db,
        form_data.username,
        form_data.password,
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return Token(
        access_token=create_access_token(str(user.id)),
        refresh_token=create_refresh_token(str(user.id)),
        expires_in=1800,
    )


@router.post("/refresh", response_model=Token)
def refresh_token(
    refresh_in: RefreshRequest,
    db: Annotated[Session, Depends(get_db)],
) -> Token:
    """
    Generate a new access token using a refresh token.
    """
    payload = decode_token(refresh_in.refresh_token)

    if payload is None or not is_refresh_token(payload):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
        )

    try:
        user_id = uuid.UUID(payload["sub"])
    except (KeyError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
        )

    user = get_user(db, user_id)

    if user is None or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
        )

    return Token(
        access_token=create_access_token(str(user.id)),
        refresh_token=create_refresh_token(str(user.id)),
        expires_in=1800,
    )


@router.get("/me", response_model=UserOut)
def read_current_user(
    current_user: Annotated[
        UserOut,
        Depends(get_current_active_user),
    ],
) -> UserOut:
    """
    Return the currently authenticated user.
    """
    return current_user
