"""Fire metrics: area, perimeter, spread rate, centroid."""
from __future__ import annotations
import math
import numpy as np
from .grid import CellState, burned_mask

def burned_cells(state: np.ndarray) -> int:
    return int(burned_mask(state).sum())

def area_hectares(state: np.ndarray, cell_size_m: float) -> float:
    return burned_cells(state) * cell_size_m**2 / 10_000.0

def perimeter_m(state: np.ndarray, cell_size_m: float) -> float:
    """Length of the boundary between burned/burning and other cells."""
    mask = burned_mask(state)
    padded = np.pad(mask, 1, constant_values=False)
    # transitions across padded rows/cols count every boundary edge once
    edges = int((padded[1:, :] != padded[:-1, :]).sum())
    edges += int((padded[:, 1:] != padded[:, :-1]).sum())
    return edges * cell_size_m

def centroid(state: np.ndarray) -> tuple[float, float]:
    rows, cols = np.where(burned_mask(state))
    if len(rows) == 0:
        return (float("nan"), float("nan"))
    return float(rows.mean()), float(cols.mean())

def max_spread_m(state: np.ndarray, ignition: tuple[int, int],
                 cell_size_m: float) -> float:
    rows, cols = np.where(burned_mask(state))
    if len(rows) == 0:
        return 0.0
    d = np.hypot(rows - ignition[0], cols - ignition[1])
    return float(d.max() * cell_size_m)

def rate_of_spread_m_per_min(state: np.ndarray, ignition: tuple[int, int],
                             cell_size_m: float, minutes: float) -> float:
    if minutes <= 0:
        raise ValueError("minutes must be positive")
    return max_spread_m(state, ignition, cell_size_m) / minutes

def directional_extent_cells(state: np.ndarray,
                             ignition: tuple[int, int]) -> dict[str, int]:
    rows, cols = np.where(burned_mask(state))
    if len(rows) == 0:
        return {"north": 0, "south": 0, "east": 0, "west": 0}
    return {
        "north": int(ignition[0] - rows.min()),
        "south": int(rows.max() - ignition[0]),
        "east": int(cols.max() - ignition[1]),
        "west": int(ignition[1] - cols.min()),
    }

def summarize(state: np.ndarray, ignition: tuple[int, int],
              cell_size_m: float, minutes: float) -> dict:
    cr, cc = centroid(state)
    return {
        "burned_cells": burned_cells(state),
        "area_ha": round(area_hectares(state, cell_size_m), 2),
        "perimeter_m": round(perimeter_m(state, cell_size_m), 1),
        "max_spread_m": round(max_spread_m(state, ignition, cell_size_m), 1),
        "rate_of_spread_m_per_min": round(
            rate_of_spread_m_per_min(state, ignition, cell_size_m, minutes), 2),
        "centroid_row": round(cr, 2),
        "centroid_col": round(cc, 2),
        "extent_cells": directional_extent_cells(state, ignition),
        "duration_min": minutes,
    }
