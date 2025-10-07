from dataclasses import dataclass
from uuid import UUID, uuid4

@dataclass(frozen=True)
class CropId:
    value: UUID

    @staticmethod
    def new() -> "CropId":
        return CropId(uuid4())
