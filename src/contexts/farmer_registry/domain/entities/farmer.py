from dataclasses import dataclass, field
from datetime import datetime
from ..value_objects.farmer_id import FarmerId
from ..value_objects.address import Address

@dataclass
class Farmer:
    id: FarmerId
    name: str
    address: Address
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)
    deleted_at: datetime | None = None

    def rename(self, new_name: str):
        if not new_name or len(new_name) < 2:
            raise ValueError("name too short")
        self.name = new_name
