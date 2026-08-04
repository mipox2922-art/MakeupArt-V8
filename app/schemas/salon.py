from __future__ import annotations

import uuid

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models.salon import SubscriptionPlan


class SalonBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(..., min_length=2, max_length=150)
    phone: str | None = Field(default=None, max_length=30)
    email: EmailStr | None = None
    instagram: str | None = Field(default=None, max_length=100)
    tiktok: str | None = Field(default=None, max_length=100)
    facebook: str | None = Field(default=None, max_length=100)
    location: str | None = Field(default=None, max_length=255)
    logo_url: str | None = Field(default=None, max_length=500)


class SalonCreate(SalonBase):
    """Schema for creating a salon."""
    pass


class SalonUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=2, max_length=150)
    phone: str | None = Field(default=None, max_length=30)
    email: EmailStr | None = None
    instagram: str | None = Field(default=None, max_length=100)
    tiktok: str | None = Field(default=None, max_length=100)
    facebook: str | None = Field(default=None, max_length=100)
    location: str | None = Field(default=None, max_length=255)
    logo_url: str | None = Field(default=None, max_length=500)
    subscription_plan: SubscriptionPlan | None = None


class SalonOut(SalonBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    subscription_plan: SubscriptionPlan
