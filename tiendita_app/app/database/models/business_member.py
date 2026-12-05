from datetime import datetime, timezone
from sqlalchemy import Integer, Boolean, ForeignKey, UniqueConstraint, CheckConstraint #uniquecontraint hace que no se repitan combinaciones de columnas
from sqlalchemy.dialects.mssql import DATETIME2
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..engine import Base
from .user import User
from .business import Business
from .role import Role

class BusinessMember(Base):
    __tablename__ = "business_members"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    business_id: Mapped[int] = mapped_column(Integer, ForeignKey("businesses.id"), nullable=False, index=True)
    role_id: Mapped[int] = mapped_column(Integer, ForeignKey("roles.id"), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    joined_at: Mapped[datetime] = mapped_column(DATETIME2, default=lambda:datetime.now(timezone.utc).replace(tzinfo=None), nullable=False) #cuando se unio al trabajo
    left_at: Mapped[datetime | None] = mapped_column(DATETIME2, nullable=True)
    #relaciones con usuario, negocio y rol de la cuenta
    user: Mapped[User] = relationship(back_populates="memberships")# backpopluates crea una relación bidireccional sincronizada entre dos modelos (tablas)
    business: Mapped[Business] = relationship(back_populates="members")
    role: Mapped[Role] = relationship()

    __table_args__ = (UniqueConstraint("user_id", "business_id", name="uq_business_members_user_business"), #impedir que un usuario tenga mas de una membresia en el mismo negocio
                      CheckConstraint("left_at IS NULL OR left_at >= joined_at",name="ck_business_members_dates"), #restriccion, la fecha de salida no puede ser antes que la de creacion
                      CheckConstraint("(is_active = 1 AND left_at IS NULL) OR (is_active = 0 AND left_at IS NOT NULL)", name="ck_business_members_active_state"))
    