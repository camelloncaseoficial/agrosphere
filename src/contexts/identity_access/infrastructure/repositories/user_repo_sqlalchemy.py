from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select
from ...domain.repositories.user_repo import UserRepository
from ...domain.entities.user import User
from ...domain.value_objects.user_id import UserId
from ...domain.value_objects.email import Email
from ...infrastructure.orm.models import UserModel
from ...infrastructure.orm.mappers import to_model, to_entity


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, session: Session):
        self.session = session

    def add(self, user: User) -> None:
        self.session.add(to_model(user))

    def get(self, user_id: UserId) -> Optional[User]:
        m = self.session.get(UserModel, user_id.value)
        return to_entity(m) if m else None

    def get_by_email(self, email: Email) -> Optional[User]:
        stmt = select(UserModel).where(UserModel.email == email.value)
        m = self.session.execute(stmt).scalars().first()
        return to_entity(m) if m else None
