from fastapi import APIRouter

from app.api.v1.auth import router as auth_router
from app.api.v1.salons import router as salons_router
from app.api.v1.users import router as users_router

api_router = APIRouter()

# Authentication
api_router.include_router(auth_router)

# Users
api_router.include_router(users_router)

# Salons
api_router.include_router(salons_router)
