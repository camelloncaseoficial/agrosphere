from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr, Field
from ...application.dto.commands import RegisterUserCommand
from ...application.use_cases import register_user
from ...application.dto.responses import UserResponse
from ...infrastructure.uow_sqlalchemy import SqlAlchemyUnitOfWork

router = APIRouter(prefix="/v1/users", tags=["users"])


class RegisterUserBody(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


def uow_provider():
    return SqlAlchemyUnitOfWork()


@router.post("", response_model=UserResponse)
def register(body: RegisterUserBody, uow=Depends(uow_provider)):
    with uow as tx:
        cmd = RegisterUserCommand(email=body.email, password_hash=body.password)
        return register_user.handle(cmd, tx)
