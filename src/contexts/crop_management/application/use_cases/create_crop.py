from ..uow import UnitOfWork
from ..dto.commands import CreateCropCommand
from ..dto.responses import CropResponse
from ...domain.entities.crop import Crop
from ...domain.value_objects.crop_id import CropId
from src.shared_kernel.domain.value_objects.date_range import DateRange
from ...domain.value_objects.inter_row_spacing import InterRowSpacing


def handle(cmd: CreateCropCommand, uow: UnitOfWork) -> CropResponse:
    crop = Crop(
        id=CropId.new(),
        name=cmd.name,
        cycle=DateRange(start=cmd.sowing_date, end=cmd.harvest_date),
        variety=cmd.variety,
        inter_row_spacing=InterRowSpacing(cmd.inter_row_spacing_m),
    )
    uow.crops.add(crop)
    uow.commit()
    return CropResponse(
        id=crop.id.value,
        name=crop.name,
        sowing_date=crop.cycle.start,
        harvest_date=crop.cycle.end,
        variety=crop.variety,
        inter_row_spacing_m=crop.inter_row_spacing.meters,
        is_active=crop.is_active,
        created_at=crop.created_at,
        deleted_at=crop.deleted_at,
    )
