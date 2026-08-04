from __future__ import annotations

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.salon import SalonOut
from app.schemas.user import UserOut


class RegisterRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    salon_name: str = Field(..., min_length=2, max_length=150)
    owner_full_name: str = Field(..., min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128)
    phone: str | None = Field(default=None, max_length=30)


class RegisterResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    salon: SalonOut
    user: UserOut


class Token(BaseModel):
    model_config = ConfigDict(extra="forbid")

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int | None = None


class RefreshRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    refresh_token: str


class TokenPayload(BaseModel):
    model_config = ConfigDict(extra="ignore")

    sub: str
    type: str
    exp: int | None = None
    iat: int | None = None
    iss: str | None = None
