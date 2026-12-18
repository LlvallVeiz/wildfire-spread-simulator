"""Simple synthetic terrain and slope effect on spread."""
from __future__ import annotations
import math
import numpy as np

def make_elevation(size: int, seed: int, relief_m: float = 120.0) -> np.ndarray:
    """Smooth synthetic hill (metres). Not real DEM data."""
    rng = np.random.default_rng(seed + 303)
    y, x = np.mgrid[0:size, 0:size]
    cx, cy = size * rng.uniform(0.3, 0.7), size * rng.uniform(0.3, 0.7)
    sigma = size / 3.0
    hill = relief_m * np.exp(-((x-cx)**2 + (y-cy)**2) / (2 * sigma**2))
    tilt = relief_m * 0.3 * (x / max(size-1, 1))
    return hill + tilt

def slope_factor(elevation: np.ndarray, r: int, c: int, nr: int, nc: int,
                 cell_size_m: float, strength: float) -> float:
    """Uphill spread is faster (flames pre-heat fuel above the front)."""
    if strength == 0:
        return 1.0
    dist = math.hypot(nr-r, nc-c) * cell_size_m
    grade = (elevation[nr, nc] - elevation[r, c]) / dist
    return float(math.exp(strength * grade))
