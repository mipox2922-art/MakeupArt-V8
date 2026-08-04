import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.salon import Salon
from app.schemas.salon import SalonCreate, SalonUpdate


def create_salon(db: Session, salon_in: SalonCreate) -> Salon:
    """
    Create a new salon.
    """
    salon = Salon(**salon_in.model_dump())
    db.add(salon)
    db.flush()
    db.refresh(salon)
    return salon


def get_salon(db: Session, salon_id: uuid.UUID) -> Salon | None:
    """
    Get a salon by its ID.
    """
    return db.get(Salon, salon_id)


def get_salon_by_email(db: Session, email: str) -> Salon | None:
    """
    Get a salon by email address.
    """
    return db.scalar(
        select(Salon).where(Salon.email == email)
    )


def update_salon(
    db: Session,
    salon: Salon,
    salon_in: SalonUpdate,
) -> Salon:
    """
    Update an existing salon.
    """
    update_data = salon_in.model_dump(
        exclude_unset=True,
        exclude_none=True,
    )

    for field, value in update_data.items():
        setattr(salon, field, value)

    db.add(salon)
    db.flush()
    db.refresh(salon)

    return salon


def delete_salon(
    db: Session,
    salon: Salon,
) -> None:
    """
    Delete a salon.
    """
    db.delete(salon)
    db.flush()
