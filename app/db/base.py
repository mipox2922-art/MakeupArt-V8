"""
Import all SQLAlchemy models here so Alembic can discover them
when generating database migrations.
"""

from app.db.base_class import Base
from app.models.salon import Salon
from app.models.user import User

__all__ = (
    "Base",
    "User",
    "Salon",
)
