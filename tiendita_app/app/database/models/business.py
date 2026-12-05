from typing import TYPE_CHECKING
from datetime import datetime, timezone
from sqlalchemy import Integer, String, Unicode, Boolean, ForeignKey
from sqlalchemy.dialects.mssql import DATETIME2
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..engine import Base
from .business_type import BusinessType

if TYPE_CHECKING:
    from .business_member import BusinessMember

class Business(Base):
    __tablename__ = "businesses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True) #referenciar al id de la tabla de clave foranea y un indice para buscar mejor
    business_type_id: Mapped[int] = mapped_column(Integer, ForeignKey("business_types.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(Unicode(150), nullable=False)
    custom_type: Mapped[str | None] = mapped_column(Unicode(100), nullable=True)
    address: Mapped[str | None] = mapped_column(Unicode(200), nullable=True) #correo
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False) #negocio activo y no
    #ficha de creacion
    created_at: Mapped[datetime] = mapped_column(DATETIME2, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None), nullable=False) #lambda es una palapra para hacer unciones, es como hacer suma = lambda a, b: a + b, esta funcion entrega el tiempo nuevo a sql cada que lo necesite
    #relacion
    business_type: Mapped[BusinessType] = relationship(back_populates="businesses")
    members: Mapped[list["BusinessMember"]] = relationship(back_populates="business")