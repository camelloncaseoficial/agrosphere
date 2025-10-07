from dataclasses import dataclass

@dataclass
class RegisterUserCommand:
    email: str
    password_hash: str
