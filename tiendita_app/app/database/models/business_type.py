from sqlalchemy import Integer, String, Unicode, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from ..engine import Base
from typing import TYPE_CHECKING # constante booleana que vale False cuando el programa se ejecuta normalmente en Python, pero que los verificadores de tipos estáticos (como mypy o pyright) tratan como True al analizar el código
from sqlalchemy.orm import relationship

if TYPE_CHECKING:
    from .business import Business

class BusinessType(Base):
    __tablename__ = "business_types"
    id: Mapped[int] = mapped_column(Integer, primary_key=True) #unicode es para cadenas de texto con caracteres especiales
    code: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(Unicode(100), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Unicode(250), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    businesses: Mapped[list["Business"]] = relationship(back_populates="business_type")
    #el mapped business Se utiliza para definir el tipo de dato de una relación de uno a muchos (o de muchos a muchos) osea agarra una lista de objetos, se escribe en comillas para evitar errores de importacion circular
