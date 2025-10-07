from dataclasses import dataclass

@dataclass(frozen=True)
class Address:
    street: str
    city: str
    state: str
    postal_code: str
    country: str = "BR"

    def __post_init__(self):
        if not self.street or not self.city:
            raise ValueError("street and city are required")
