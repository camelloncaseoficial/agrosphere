from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from ..exceptions import CropRuleViolation
from ..value_objects.crop_id import CropId
from src.shared_kernel.domain.value_objects.date_range import DateRange
from ..value_objects.inter_row_spacing import InterRowSpacing


@dataclass
class Crop:
    id: CropId
    name: str
    cycle: DateRange              # sowing..harvest
    variety: str | None
    inter_row_spacing: InterRowSpacing
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)
    deleted_at: datetime | None = None

    def rename(self, new_name: str):
        if not new_name or len(new_name) < 2:
            raise CropRuleViolation("name too short")
        self.name = new_name

    def deactivate(self, when: datetime):
        if not self.is_active:
            return
        self.is_active = False
        self.deleted_at = when
