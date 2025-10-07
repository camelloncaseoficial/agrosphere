from ...domain.entities.crop import Crop
from ...domain.value_objects.crop_id import CropId
from src.shared_kernel.domain.value_objects.date_range import DateRange
from ...domain.value_objects.inter_row_spacing import InterRowSpacing
from .models import CropModel


def to_model(e: Crop) -> CropModel:
    return CropModel(
        id=e.id.value,
        name=e.name,
        sowing_date=e.cycle.start,
        harvest_date=e.cycle.end,
        variety=e.variety,
        inter_row_spacing_m=e.inter_row_spacing.meters,
        is_active=e.is_active,
        created_at=e.created_at,
        deleted_at=e.deleted_at,
    )


def to_entity(m: CropModel) -> Crop:
    return Crop(
        id=CropId(m.id),
        name=m.name,
        cycle=DateRange(m.sowing_date, m.harvest_date),
        variety=m.variety,
        inter_row_spacing=InterRowSpacing(m.inter_row_spacing_m),
        is_active=m.is_active,
        created_at=m.created_at,
        deleted_at=m.deleted_at,
    )
