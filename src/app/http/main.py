from fastapi import FastAPI
from src.contexts.crop_management.interface.api.routers import router as crop_router
from src.contexts.farmer_registry.interface.api.routers import router as farmer_router
from src.contexts.identity_access.interface.api.routers import router as identity_router

from src.shared_kernel.infrastructure.db.session import engine
from src.contexts.crop_management.infrastructure.orm.models import Base as CropBase
from src.contexts.farmer_registry.infrastructure.orm.models import Base as FarmerBase
from src.contexts.identity_access.infrastructure.orm.models import Base as IdentityBase

app = FastAPI(title="AgroSphere DDD Skeleton")


@app.on_event("startup")
def on_startup():
    # Quick start: create tables (use Alembic in production)
    CropBase.metadata.create_all(bind=engine)
    FarmerBase.metadata.create_all(bind=engine)
    IdentityBase.metadata.create_all(bind=engine)


app.include_router(crop_router)
app.include_router(farmer_router)
app.include_router(identity_router)
