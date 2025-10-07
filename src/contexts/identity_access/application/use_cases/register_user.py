from ..uow import UnitOfWork
from ..dto.commands import RegisterUserCommand
from ..dto.responses import UserResponse
from ...domain.entities.user import User
from ...domain.value_objects.user_id import UserId
from ...domain.value_objects.email import Email
from ...domain.value_objects.password_hash import PasswordHash

def handle(cmd: RegisterUserCommand, uow: UnitOfWork) -> UserResponse:
    user = User(
        id=UserId.new(),
        email=Email(cmd.email),
        password_hash=PasswordHash(cmd.password_hash),
    )
    existing = uow.users.get_by_email(user.email)
    if existing:
        raise ValueError("email already registered")

    uow.users.add(user)
    uow.commit()
    return UserResponse(
        id=user.id.value,
        email=user.email.value,
        is_active=user.is_active,
        created_at=user.created_at
    )
