from dataclasses import dataclass
from uuid import UUID, uuid4

@dataclass(frozen=True)
class FarmerId:
    value: UUID

    @staticmethod
    def new() -> "FarmerId":
        return FarmerId(uuid4())
