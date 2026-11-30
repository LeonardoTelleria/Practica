from sqlalchemy import select
from app.database.engine import get_session
from app.database.models import Business, BusinessType

with get_session() as session: #recuperar primera categoria
    statement = select(BusinessType).where(BusinessType.code == "GROCERY")
    business_type = session.execute(statement).scalar_one()
    statement = select(Business).where(Business.name == "Pulperia de prueba", Business.business_type_id == business_type.id)
    business = session.execute(statement).scalar_one_or_none()
    if business is None:
        business = Business(name="Pulperia de prueba", business_type=business_type)
        session.add(business)
        session.flush()
    print("ID: ", business.id)
    print("Negocio: ", business.name)
    print("Categoria: ", business.business_type.name)
    print("\nNegocios de esta categoria: ")