from dataclasses import dataclass

@dataclass
class RegisterFarmerCommand:
    name: str
    street: str
    city: str
    state: str
    postal_code: str
    country: str = "BR"
