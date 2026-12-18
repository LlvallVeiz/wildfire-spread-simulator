"""Core cellular simulation loop."""
from __future__ import annotations
from dataclasses import dataclass, field
import numpy as np
from .config import ScenarioConfig
from .fuel import make_fuel_map, make_moisture_map
from .terrain import make_elevation, slope_factor
from .wind import Wind
from .grid import CellState, NEIGHBORS_8, state_counts
from .ignition import ignition_probability
from .firebreak import apply_vertical_firebreak, apply_suppression
from . import metrics
from .validation import validate_config, validate_map

@dataclass
class SimulationResult:
    config: ScenarioConfig
    state: np.ndarray
    fuel: np.ndarray
    moisture: np.ndarray
    elevation: np.ndarray
    area_history_ha: list[float] = field(default_factory=list)
    burning_history: list[int] = field(default_factory=list)
    steps_run: int = 0
    extinguished_by_suppression: int = 0

    @property
    def minutes(self) -> float:
        return self.steps_run * self.config.step_minutes

    def summary(self) -> dict:
        out = metrics.summarize(self.state, self.config.ignition,
                                self.config.cell_size_m,
                                max(self.minutes, self.config.step_minutes))
        out.update({
            "scenario": self.config.name,
            "seed": self.config.seed,
            "steps_run": self.steps_run,
            "counts": state_counts(self.state),
            "extinguished_by_suppression": self.extinguished_by_suppression,
        })
        return out

def run_simulation(config: ScenarioConfig) -> SimulationResult:
    validate_config(config)
    n = config.grid_size
    rng = np.random.default_rng(config.seed)
    fuel = make_fuel_map(n, config.seed, config.fuel_mean)
    moisture = make_moisture_map(n, config.seed, config.moisture)
    elevation = make_elevation(n, config.seed)
    validate_map(fuel, n, "fuel"); validate_map(moisture, n, "moisture")
    wind = Wind(config.wind_speed_ms, config.wind_direction_deg)
    state = np.zeros((n, n), dtype=int)
    burn_left = np.zeros((n, n), dtype=int)
    if config.firebreak_col_offset is not None:
        apply_vertical_firebreak(
            state, config.ignition[1] + config.firebreak_col_offset,
            config.firebreak_width)
    ir, ic = config.ignition
    state[ir, ic] = CellState.BURNING
    burn_left[ir, ic] = config.burn_duration_steps
    result = SimulationResult(config, state, fuel, moisture, elevation)
    for step in range(config.steps):
        if config.suppression_step is not None and step == config.suppression_step:
            result.extinguished_by_suppression += apply_suppression(
                state, moisture, (ir, ic), config.suppression_radius)
        burning = np.argwhere(state == CellState.BURNING)
        if len(burning) == 0:
            break
        newly: list[tuple[int, int]] = []
        for r, c in burning:
            for dr, dc in NEIGHBORS_8:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < n and 0 <= nc < n):
                    continue
                if state[nr, nc] != CellState.UNBURNED:
                    continue
                slope = slope_factor(elevation, r, c, nr, nc,
                                     config.cell_size_m, config.slope_strength)
                p = ignition_probability(config.base_probability, fuel[nr, nc],
                                         moisture[nr, nc], wind, dr, dc, slope)
                if rng.random() < p:
                    newly.append((nr, nc))
        burn_left[state == CellState.BURNING] -= 1
        state[(state == CellState.BURNING) & (burn_left <= 0)] = CellState.BURNED
        for r, c in newly:
            if state[r, c] == CellState.UNBURNED:
                state[r, c] = CellState.BURNING
                burn_left[r, c] = config.burn_duration_steps
        result.steps_run = step + 1
        result.area_history_ha.append(
            metrics.area_hectares(state, config.cell_size_m))
        result.burning_history.append(int((state == CellState.BURNING).sum()))
    return result
