from dataclasses import dataclass, field
from datetime import datetime
from ..value_objects.user_id import UserId
from ..value_objects.email import Email
from ..value_objects.password_hash import PasswordHash

@dataclass
class User:
    id: UserId
    email: Email
    password_hash: PasswordHash
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)
