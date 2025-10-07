from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

@dataclass
class UserResponse:
    id: UUID
    email: str
    is_active: bool
    created_at: datetime
