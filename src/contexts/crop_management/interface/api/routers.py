from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field
from datetime import date
from ...application.dto.commands import CreateCropCommand
from ...application.use_cases import create_crop
from ...application.dto.responses import CropResponse
from ...infrastructure.uow_sqlalchemy import SqlAlchemyUnitOfWork

router = APIRouter(prefix="/v1/crops", tags=["crops"])

class CreateCropBody(BaseModel):
    name: str = Field(min_length=2)
    sowing_date: date
    harvest_date: date
    variety: str | None = None
    inter_row_spacing_m: float = Field(gt=0)

def uow_provider():
    return SqlAlchemyUnitOfWork()

@router.post("", response_model=CropResponse)
def create(body: CreateCropBody, uow = Depends(uow_provider)):
    with uow as tx:
        cmd = CreateCropCommand(**body.model_dump())
        return create_crop.handle(cmd, tx)
