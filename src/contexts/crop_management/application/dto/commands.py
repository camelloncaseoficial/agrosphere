from dataclasses import dataclass
from datetime import date

@dataclass
class CreateCropCommand:
    name: str
    sowing_date: date
    harvest_date: date
    variety: str | None
    inter_row_spacing_m: float
