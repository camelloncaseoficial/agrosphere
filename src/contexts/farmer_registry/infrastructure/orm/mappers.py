from ...domain.entities.farmer import Farmer
from ...domain.value_objects.farmer_id import FarmerId
from ...domain.value_objects.address import Address
from .models import FarmerModel


def to_model(e: Farmer) -> FarmerModel:
    return FarmerModel(
        id=e.id.value,
        name=e.name,
        street=e.address.street,
        city=e.address.city,
        state=e.address.state,
        postal_code=e.address.postal_code,
        country=e.address.country,
        is_active=e.is_active,
        created_at=e.created_at,
        deleted_at=e.deleted_at,
    )


def to_entity(m: FarmerModel) -> Farmer:
    return Farmer(
        id=FarmerId(m.id),
        name=m.name,
        address=Address(
            street=m.street, city=m.city, state=m.state,
            postal_code=m.postal_code, country=m.country
        ),
        is_active=m.is_active,
        created_at=m.created_at,
        deleted_at=m.deleted_at,
    )
