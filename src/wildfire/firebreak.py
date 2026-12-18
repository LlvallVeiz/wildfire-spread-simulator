"""Firebreak (fuel-free strip) and simple suppression actions."""
from __future__ import annotations
import numpy as np
from .grid import CellState

def apply_vertical_firebreak(state: np.ndarray, col: int, width: int = 2) -> int:
    """Mark a full-height vertical strip as non-burnable. Returns cells set."""
    if width < 1:
        raise ValueError("width must be at least 1")
    cols = [c for c in range(col, col + width) if 0 <= c < state.shape[1]]
    if not cols:
        raise ValueError("firebreak column outside grid")
    changed = 0
    for c in cols:
        changed += int((state[:, c] == CellState.UNBURNED).sum())
        state[:, c] = CellState.FIREBREAK
    return changed

def apply_horizontal_firebreak(state: np.ndarray, row: int, width: int = 2) -> int:
    if width < 1:
        raise ValueError("width must be at least 1")
    rows = [r for r in range(row, row + width) if 0 <= r < state.shape[0]]
    if not rows:
        raise ValueError("firebreak row outside grid")
    changed = 0
    for r in rows:
        changed += int((state[r, :] == CellState.UNBURNED).sum())
        state[r, :] = CellState.FIREBREAK
    return changed

def apply_suppression(state: np.ndarray, moisture: np.ndarray,
                      centre: tuple[int, int], radius: int,
                      moisture_boost: float = 0.45) -> int:
    """Water drop: wet the fuel in a disc and douse burning cells there.

    Returns the number of burning cells extinguished (moved to BURNED).
    """
    if radius < 0:
        raise ValueError("radius must be >= 0")
    cr, cc = centre
    extinguished = 0
    for r in range(max(0, cr-radius), min(state.shape[0], cr+radius+1)):
        for c in range(max(0, cc-radius), min(state.shape[1], cc+radius+1)):
            if (r-cr)**2 + (c-cc)**2 <= radius**2:
                moisture[r, c] = min(1.0, moisture[r, c] + moisture_boost)
                if state[r, c] == CellState.BURNING:
                    state[r, c] = CellState.BURNED
                    extinguished += 1
    return extinguished
