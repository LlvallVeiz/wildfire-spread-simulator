"""Synthetic fuel-load and fuel-moisture maps (deterministic per seed)."""
from __future__ import annotations
import numpy as np

def _smooth(a: np.ndarray, passes: int = 2) -> np.ndarray:
    out = a.astype(float).copy()
    for _ in range(passes):
        out = (out + np.roll(out,1,0) + np.roll(out,-1,0)
               + np.roll(out,1,1) + np.roll(out,-1,1)) / 5.0
    return out

def make_fuel_map(size: int, seed: int, mean: float = 0.8) -> np.ndarray:
    """Heterogeneous fuel load in roughly [0.2, 1.2], centred near mean.

    A smoothed random field mimics patchy vegetation. This is synthetic
    educational data, not a real fuel model (e.g. Scott & Burgan classes).
    """
    if size < 1:
        raise ValueError("size must be positive")
    rng = np.random.default_rng(seed + 101)
    field = _smooth(rng.random((size, size)))
    field = field / field.mean() * mean
    return np.clip(field, 0.05, 1.5)

def make_moisture_map(size: int, seed: int, moisture: float,
                      variation: float = 0.03) -> np.ndarray:
    """Moisture fraction map around a scenario mean, clipped to [0, 1]."""
    if not 0.0 <= moisture <= 1.0:
        raise ValueError("moisture must be in [0, 1]")
    rng = np.random.default_rng(seed + 202)
    field = moisture + variation * _smooth(rng.standard_normal((size, size)), 1)
    return np.clip(field, 0.0, 1.0)

def fuel_factor(fuel_load: float) -> float:
    """More fuel -> easier ignition, saturating above a load of ~1."""
    return float(min(max(fuel_load, 0.0), 1.2))

def moisture_factor(moisture: float) -> float:
    """Exponential damping: wet fuel is much harder to ignite."""
    return float(np.exp(-2.0 * min(max(moisture, 0.0), 1.0)))
