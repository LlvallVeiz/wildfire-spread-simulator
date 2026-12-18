"""Neighbour ignition probability model.

p = base * fuel_factor * moisture_factor * wind_factor * slope_factor
    / neighbour_distance, clipped to [0, 0.95].

This is an educational cellular approximation inspired by concepts in
Rothermel (1972) and FARSITE (Finney, 1998); it is NOT calibrated and
must not be used for operational fire prediction.
"""
from __future__ import annotations
import math
from .fuel import fuel_factor, moisture_factor
from .wind import Wind, wind_factor

MAX_P = 0.95

def ignition_probability(base: float, fuel_load: float, moisture: float,
                         wind: Wind, d_row: int, d_col: int,
                         slope: float = 1.0) -> float:
    dist = math.hypot(d_row, d_col)
    if dist == 0:
        return 0.0
    p = (base * fuel_factor(fuel_load) * moisture_factor(moisture)
         * wind_factor(wind, d_row, d_col) * slope / dist)
    return float(min(max(p, 0.0), MAX_P))
