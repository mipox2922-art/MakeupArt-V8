from __future__ import annotations

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_active_user, require_roles
from app.crud.crud_user import (
    create_staff_user,
    delete_user,
    get_user,
    get_user_by_email,
    list_salon_users,
    update_user,
)
from app.db.session import get_db
from app.models.user import User, UserRole
from app.schemas.user import UserCreateStaff, UserOut, UserUpdate

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get("/me", response_model=UserOut)
def read_own_profile(
    current_user: Annotated[User, Depends(get_current_active_user)],
) -> UserOut:
    """Return the authenticated user's profile."""
    return current_user


@router.patch("/me", response_model=UserOut)
def update_own_profile(
    user_in: UserUpdate,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
) -> UserOut:
    """Update the authenticated user's profile."""
    try:
        user = update_user(db, current_user, user_in)
        db.commit()
        db.refresh(user)
        return user
    except Exception:
        db.rollback()
        raise


@router.get("", response_model=list[UserOut])
def list_staff(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[
        User,
        Depends(require_roles(UserRole.OWNER, UserRole.ADMIN)),
    ],
) -> list[UserOut]:
    """List all users in the current salon."""
    return list_salon_users(db, current_user.salon_id)


@router.post(
    "",
    response_model=UserOut,
    status_code=status.HTTP_201_CREATED,
)
def create_staff(
    user_in: UserCreateStaff,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[
        User,
        Depends(require_roles(UserRole.OWNER, UserRole.ADMIN)),
    ],
) -> UserOut:
    """Create a new staff user."""

    if get_user_by_email(db, user_in.email):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already in use",
        )

    if (
        user_in.role == UserRole.OWNER
        and current_user.role != UserRole.ADMIN
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can create owner accounts",
        )

    try:
        user = create_staff_user(
            db,
            user_in,
            current_user.salon_id,
        )

        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_staff(
    user_id: uuid.UUID,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[
        User,
        Depends(require_roles(UserRole.OWNER, UserRole.ADMIN)),
    ],
) -> None:
    """Delete a staff member."""

    target = get_user(db, user_id)

    if target is None or target.salon_id != current_user.salon_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    if target.id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete your own account",
        )

    try:
        delete_user(db, target)
        db.commit()
    except Exception:
        db.rollback()
        raise
