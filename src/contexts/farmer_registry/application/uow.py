from typing import Protocol
from ..domain.repositories.farmer_repo import FarmerRepository

class UnitOfWork(Protocol):
    farmers: FarmerRepository
    def commit(self) -> None: ...
    def rollback(self) -> None: ...
