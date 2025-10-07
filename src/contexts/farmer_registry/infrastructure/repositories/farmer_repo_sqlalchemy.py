from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select
from ...domain.repositories.farmer_repo import FarmerRepository
from ...domain.entities.farmer import Farmer
from ...domain.value_objects.farmer_id import FarmerId
from ...infrastructure.orm.models import FarmerModel
from ...infrastructure.orm.mappers import to_model, to_entity


class SqlAlchemyFarmerRepository(FarmerRepository):
    def __init__(self, session: Session):
        self.session = session

    def add(self, farmer: Farmer) -> None:
        self.session.add(to_model(farmer))

    def get(self, farmer_id: FarmerId) -> Optional[Farmer]:
        m = self.session.get(FarmerModel, farmer_id.value)
        return to_entity(m) if m else None

    def list(self, name, only_active, limit, offset):
        stmt = select(FarmerModel)
        if name:
            stmt = stmt.where(FarmerModel.name.ilike(f"%{name}%"))
        if only_active:
            stmt = stmt.where(FarmerModel.is_active.is_(True))
        rows = self.session.execute(stmt.limit(limit).offset(offset)).scalars().all()
        return [to_entity(m) for m in rows]
