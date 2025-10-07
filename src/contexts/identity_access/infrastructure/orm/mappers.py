from ...domain.entities.user import User
from ...domain.value_objects.user_id import UserId
from ...domain.value_objects.email import Email
from ...domain.value_objects.password_hash import PasswordHash
from .models import UserModel


def to_model(e: User) -> UserModel:
    return UserModel(
        id=e.id.value,
        email=e.email.value,
        password_hash=e.password_hash.value,
        is_active=e.is_active,
        created_at=e.created_at,
    )


def to_entity(m: UserModel) -> User:
    return User(
        id=UserId(m.id),
        email=Email(m.email),
        password_hash=PasswordHash(m.password_hash),
        is_active=m.is_active,
        created_at=m.created_at,
    )
