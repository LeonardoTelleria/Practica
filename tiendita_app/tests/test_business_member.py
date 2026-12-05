from sqlalchemy.orm import configure_mappers #Es una función que inicializa y configura los mapeos ORM registrados, incluidas sus relaciones
from sqlalchemy import select
from app.database.engine import get_session
from app.database.models import BusinessMember

configure_mappers()
print("Relaciones ORM configuradas correctamente.")
with get_session() as session:
    members = session.execute(select(BusinessMember)).scalars().all()
    print("Membresías registradas:", len(members))  