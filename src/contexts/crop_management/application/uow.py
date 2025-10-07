from typing import Protocol
from ..domain.repositories.crop_repo import CropRepository

class UnitOfWork(Protocol):
    crops: CropRepository
    def commit(self) -> None: ...
    def rollback(self) -> None: ...
