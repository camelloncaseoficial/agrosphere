from typing import Protocol
from ..domain.repositories.user_repo import UserRepository

class UnitOfWork(Protocol):
    users: UserRepository
    def commit(self) -> None: ...
    def rollback(self) -> None: ...
