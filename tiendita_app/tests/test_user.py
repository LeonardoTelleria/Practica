
from sqlalchemy import select
from app.database.engine import get_session
from app.database.models import User, Role

with get_session() as session:
    statement = select(User)
    users = session.execute(statement).scalars().all() #scalar devuelve una lista de objetos accesibles
    statement = select(Role).where(Role.scope == "PLATFORM")
    roles = session.execute(statement).scalars().all()
    print("Usuarios registrados:", len(users))
    for role in roles:
        print("Rol global:", role.name)