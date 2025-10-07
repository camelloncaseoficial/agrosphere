from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select
from ...domain.repositories.crop_repo import CropRepository
from ...domain.entities.crop import Crop
from ...domain.value_objects.crop_id import CropId
from ...infrastructure.orm.models import CropModel
from ...infrastructure.orm.mappers import to_model, to_entity


class SqlAlchemyCropRepository(CropRepository):
    def __init__(self, session: Session):
        self.session = session

    def add(self, crop: Crop) -> None:
        self.session.add(to_model(crop))

    def get(self, crop_id: CropId) -> Optional[Crop]:
        m = self.session.get(CropModel, crop_id.value)
        return to_entity(m) if m else None

    def list(self, name, only_active, limit, offset):
        stmt = select(CropModel)
        if name:
            stmt = stmt.where(CropModel.name.ilike(f"%{name}%"))
        if only_active:
            stmt = stmt.where(CropModel.is_active.is_(True))
        rows = self.session.execute(stmt.limit(limit).offset(offset)).scalars().all()
        return [to_entity(m) for m in rows]

    def remove(self, crop: Crop) -> None:
        m = self.session.get(CropModel, crop.id.value)
        if m:
            self.session.delete(m)
