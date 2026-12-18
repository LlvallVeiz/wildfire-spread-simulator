"""Input validation helpers shared by CLI and library users."""
from __future__ import annotations
import numpy as np
from .config import ScenarioConfig

def validate_config(config: ScenarioConfig) -> ScenarioConfig:
    config.validate()
    _ = config.ignition  # raises if outside grid
    return config

def validate_map(a: np.ndarray, size: int, name: str) -> np.ndarray:
    if a.shape != (size, size):
        raise ValueError(f"{name} map shape {a.shape} != ({size}, {size})")
    if not np.all(np.isfinite(a)):
        raise ValueError(f"{name} map contains non-finite values")
    return a
