from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from ...application.dto.commands import RegisterFarmerCommand
from ...application.use_cases import register_farmer
from ...application.dto.responses import FarmerResponse
from ...infrastructure.uow_sqlalchemy import SqlAlchemyUnitOfWork

router = APIRouter(prefix="/v1/farmers", tags=["farmers"])

class RegisterFarmerBody(BaseModel):
    name: str = Field(min_length=2)
    street: str
    city: str
    state: str
    postal_code: str
    country: str = "BR"

def uow_provider():
    return SqlAlchemyUnitOfWork()

@router.post("", response_model=FarmerResponse)
def register(body: RegisterFarmerBody, uow = Depends(uow_provider)):
    with uow as tx:
        cmd = RegisterFarmerCommand(**body.model_dump())
        return register_farmer.handle(cmd, tx)
