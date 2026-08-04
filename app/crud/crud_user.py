import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import get_password_hash, verify_password
from app.models.user import User, UserRole
from app.schemas.auth import RegisterRequest
from app.schemas.user import UserCreateStaff, UserUpdate


def get_user_by_email(db: Session, email: str) -> User | None:
    """Return a user by email address."""
    return db.scalar(
        select(User).where(User.email == email.lower())
    )


def is_email_taken(db: Session, email: str) -> bool:
    """Check whether an email is already registered."""
    return get_user_by_email(db, email) is not None


def get_user(db: Session, user_id: uuid.UUID) -> User | None:
    """Return a user by ID."""
    return db.get(User, user_id)


def list_salon_users(db: Session, salon_id: uuid.UUID) -> list[User]:
    """Return all users belonging to a salon."""
    return list(
        db.scalars(
            select(User)
            .where(User.salon_id == salon_id)
            .order_by(User.created_at.desc())
        ).all()
    )


def create_owner_user(
    db: Session,
    register_in: RegisterRequest,
    salon_id: uuid.UUID,
) -> User:
    """Create the salon owner account."""

    user = User(
        email=register_in.email.lower(),
        hashed_password=get_password_hash(register_in.password),
        full_name=register_in.owner_full_name,
        phone=register_in.phone,
        role=UserRole.OWNER,
        is_active=True,
        is_verified=False,
        salon_id=salon_id,
    )

    db.add(user)
    db.flush()
    db.refresh(user)

    return user


def create_staff_user(
    db: Session,
    user_in: UserCreateStaff,
    salon_id: uuid.UUID,
) -> User:
    """Create a staff user."""

    user = User(
        email=user_in.email.lower(),
        hashed_password=get_password_hash(user_in.password),
        full_name=user_in.full_name,
        phone=user_in.phone,
        role=user_in.role,
        is_active=True,
        is_verified=False,
        salon_id=salon_id,
    )

    db.add(user)
    db.flush()
    db.refresh(user)

    return user


def update_user(
    db: Session,
    user: User,
    user_in: UserUpdate,
) -> User:
    """Update user information."""

    update_data = user_in.model_dump(
        exclude_unset=True,
        exclude_none=True,
    )

    for field, value in update_data.items():
        setattr(user, field, value)

    db.add(user)
    db.flush()
    db.refresh(user)

    return user


def delete_user(
    db: Session,
    user: User,
) -> None:
    """Delete a user."""
    db.delete(user)
    db.flush()


def authenticate_user(
    db: Session,
    email: str,
    password: str,
) -> User | None:
    """
    Authenticate a user using email and password.
    Returns None if credentials are invalid or the account is inactive.
    """

    user = get_user_by_email(db, email)

    if user is None:
        return None

    if not user.is_active:
        return None

    if not verify_password(password, user.hashed_password):
        return None

    return user
