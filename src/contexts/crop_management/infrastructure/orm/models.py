from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Date, DateTime, Boolean, Float
from uuid import UUID
from datetime import datetime, date

class Base(DeclarativeBase): ...

class CropModel(Base):
    __tablename__ = "crops"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    sowing_date: Mapped[date] = mapped_column(Date)
    harvest_date: Mapped[date] = mapped_column(Date)
    variety: Mapped[str | None] = mapped_column(String(120), nullable=True)
    inter_row_spacing_m: Mapped[float] = mapped_column(Float)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
