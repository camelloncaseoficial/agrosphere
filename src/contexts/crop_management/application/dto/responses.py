from dataclasses import dataclass
from uuid import UUID
from datetime import date, datetime

@dataclass
class CropResponse:
    id: UUID
    name: str
    sowing_date: date
    harvest_date: date
    variety: str | None
    inter_row_spacing_m: float
    is_active: bool
    created_at: datetime
    deleted_at: datetime | None
