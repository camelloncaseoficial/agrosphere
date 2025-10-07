from dataclasses import dataclass

@dataclass(frozen=True)
class InterRowSpacing:
    meters: float
    def __post_init__(self):
        if self.meters <= 0:
            raise ValueError("inter_row_spacing must be > 0")
