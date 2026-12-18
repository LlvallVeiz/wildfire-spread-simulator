"""Cell states and small grid helpers."""
from __future__ import annotations
from enum import IntEnum
import numpy as np

class CellState(IntEnum):
    UNBURNED = 0
    BURNING = 1
    BURNED = 2
    FIREBREAK = 3

NEIGHBORS_8 = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

def state_counts(state: np.ndarray) -> dict[str, int]:
    return {s.name.lower(): int((state == s).sum()) for s in CellState}

def burned_mask(state: np.ndarray) -> np.ndarray:
    """Cells that are burning or already burned."""
    return (state == CellState.BURNING) | (state == CellState.BURNED)

def in_bounds(row: int, col: int, shape: tuple[int, int]) -> bool:
    return 0 <= row < shape[0] and 0 <= col < shape[1]
