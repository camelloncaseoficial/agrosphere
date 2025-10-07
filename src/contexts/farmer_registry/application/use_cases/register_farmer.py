from ..uow import UnitOfWork
from ..dto.commands import RegisterFarmerCommand
from ..dto.responses import FarmerResponse
from ...domain.entities.farmer import Farmer
from ...domain.value_objects.farmer_id import FarmerId
from ...domain.value_objects.address import Address

def handle(cmd: RegisterFarmerCommand, uow: UnitOfWork) -> FarmerResponse:
    farmer = Farmer(
        id=FarmerId.new(),
        name=cmd.name,
        address=Address(
            street=cmd.street, city=cmd.city, state=cmd.state,
            postal_code=cmd.postal_code, country=cmd.country
        )
    )
    uow.farmers.add(farmer)
    uow.commit()
    return FarmerResponse(
        id=farmer.id.value,
        name=farmer.name,
        street=farmer.address.street,
        city=farmer.address.city,
        state=farmer.address.state,
        postal_code=farmer.address.postal_code,
        country=farmer.address.country,
        is_active=farmer.is_active,
        created_at=farmer.created_at
    )
