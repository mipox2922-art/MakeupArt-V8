from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_active_user, require_roles
from app.crud.crud_salon import get_salon, update_salon
from app.db.session import get_db
from app.models.user import User, UserRole
from app.schemas.salon import SalonOut, SalonUpdate

router = APIRouter(
    prefix="/salons",
    tags=["Salons"],
)


@router.get("/me", response_model=SalonOut)
def read_own_salon(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)],
) -> SalonOut:
    """
    Return the authenticated user's salon.
    """
    salon = get_salon(db, current_user.salon_id)

    if salon is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Salon not found",
        )

    return salon


@router.patch("/me", response_model=SalonOut)
def update_own_salon(
    salon_in: SalonUpdate,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[
        User,
        Depends(require_roles(UserRole.OWNER, UserRole.ADMIN)),
    ],
) -> SalonOut:
    """
    Update the authenticated user's salon.
    """
    salon = get_salon(db, current_user.salon_id)

    if salon is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Salon not found",
        )

    try:
        salon = update_salon(db, salon, salon_in)
        db.commit()
        db.refresh(salon)
        return salon
    except Exception:
        db.rollback()
        raise
