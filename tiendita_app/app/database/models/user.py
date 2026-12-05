from typing import TYPE_CHECKING
from datetime import datetime, timezone
from sqlalchemy import Integer, String, Unicode, Boolean, ForeignKey
from sqlalchemy.dialects.mssql import DATETIME2
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..engine import Base
from .role import Role

if TYPE_CHECKING:
    from .business_member import BusinessMember

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    full_name: Mapped[str] = mapped_column(Unicode(150), nullable=False)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False) #almacenar hash de contrasenia
    platform_role_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("roles.id"), nullable= True) #role del usuario
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DATETIME2, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None), nullable=False)
    update_at: Mapped[datetime | None] = mapped_column(DATETIME2, onupdate=lambda: datetime.now(timezone.utc).replace(tzinfo=None), nullable=True)
    platform_role: Mapped[ Role | None] = relationship() #onupdate en una columna define un valor o función que se asigna automáticamente cuando se ejecuta un UPDATE sobre esa fila
    memberships: Mapped[list["BusinessMember"]] = relationship(back_populates="user")
    