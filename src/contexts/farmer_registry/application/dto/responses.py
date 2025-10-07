from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

@dataclass
class FarmerResponse:
    id: UUID
    name: str
    street: str
    city: str
    state: str
    postal_code: str
    country: str
    is_active: bool
    created_at: datetime
