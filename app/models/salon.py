from __future__ import annotations

import uuid
from enum import Enum

from sqlalchemy import Enum as SqlEnum, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base, TimestampMixin


class SubscriptionPlan(str, Enum):
    FREE = "free"
    BASIC = "basic"
    PRO = "pro"
    ENTERPRISE = "enterprise"


class Salon(TimestampMixin, Base):
    __tablename__ = "salons"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        index=True,
        nullable=False,
    )

    phone: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    email: Mapped[str | None] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=True,
    )

    instagram: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    tiktok: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    facebook: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    location: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    logo_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    subscription_plan: Mapped[SubscriptionPlan] = mapped_column(
        SqlEnum(
            SubscriptionPlan,
            name="subscription_plan",
        ),
        default=SubscriptionPlan.FREE,
        nullable=False,
    )

    users: Mapped[list["User"]] = relationship(
        "User",
        back_populates="salon",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return (
            f"<Salon(id={self.id}, "
            f"name='{self.name}', "
            f"plan='{self.subscription_plan.value}')>"
        )
