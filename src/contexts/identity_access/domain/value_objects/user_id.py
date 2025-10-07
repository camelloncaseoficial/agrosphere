from dataclasses import dataclass
from uuid import UUID, uuid4

@dataclass(frozen=True)
class UserId:
    value: UUID

    @staticmethod
    def new() -> "UserId":
        return UserId(uuid4())
