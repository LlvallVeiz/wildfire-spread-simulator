"""Wind vector helpers.

Direction convention: compass degrees the wind blows *toward*
(0 = toward north / decreasing row, 90 = toward east / increasing col).
"""
from __future__ import annotations
import math
from dataclasses import dataclass

@dataclass(frozen=True)
class Wind:
    speed_ms: float = 0.0
    direction_deg: float = 90.0

    def __post_init__(self):
        if self.speed_ms < 0:
            raise ValueError("wind speed must be >= 0")

    @property
    def vector_rc(self) -> tuple[float, float]:
        """Unit vector in (row, col) coordinates."""
        rad = math.radians(self.direction_deg)
        return (-math.cos(rad), math.sin(rad))

def wind_factor(wind: Wind, d_row: int, d_col: int) -> float:
    """Ignition multiplier for spreading toward neighbour (d_row, d_col).

    Downwind spread is boosted strongly, upwind spread is damped mildly.
    The asymmetry is a deliberate simplification inspired by the way wind
    tilts flames and pre-heats fuel ahead of a fire front.
    """
    if wind.speed_ms == 0:
        return 1.0
    norm = math.hypot(d_row, d_col)
    if norm == 0:
        return 1.0
    wr, wc = wind.vector_rc
    dot = (d_row * wr + d_col * wc) / norm
    return 1.0 + 0.22 * wind.speed_ms * max(dot, 0.0) \
               + 0.04 * wind.speed_ms * min(dot, 0.0)

def compass_label(direction_deg: float) -> str:
    labels = ["N","NE","E","SE","S","SW","W","NW"]
    return labels[int((direction_deg % 360) / 45 + 0.5) % 8]
