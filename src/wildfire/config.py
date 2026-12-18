"""Scenario configuration for the wildfire spread simulator."""
from __future__ import annotations
from dataclasses import dataclass, field, asdict

@dataclass
class ScenarioConfig:
    """All knobs for one simulation run.

    Units: cell_size_m in metres, wind_speed_ms in m/s, moisture as a
    fraction in [0, 1], one time step is step_minutes long.
    """
    name: str = "calm"
    grid_size: int = 80
    steps: int = 28
    cell_size_m: float = 30.0
    step_minutes: float = 10.0
    base_probability: float = 0.55
    fuel_mean: float = 0.8
    moisture: float = 0.25
    wind_speed_ms: float = 0.0
    wind_direction_deg: float = 90.0  # compass: 90 = blowing toward east
    slope_strength: float = 0.0
    burn_duration_steps: int = 3
    seed: int = 42
    ignition_row: int | None = None
    ignition_col: int | None = None
    firebreak_col_offset: int | None = None
    firebreak_width: int = 2
    suppression_step: int | None = None
    suppression_radius: int = 6

    def validate(self) -> None:
        if self.grid_size < 5:
            raise ValueError("grid_size must be at least 5")
        if self.steps < 1:
            raise ValueError("steps must be at least 1")
        if not 0.0 <= self.moisture <= 1.0:
            raise ValueError("moisture must be in [0, 1]")
        if not 0.0 < self.base_probability <= 1.0:
            raise ValueError("base_probability must be in (0, 1]")
        if self.wind_speed_ms < 0:
            raise ValueError("wind_speed_ms must be >= 0")
        if self.cell_size_m <= 0 or self.step_minutes <= 0:
            raise ValueError("cell_size_m and step_minutes must be positive")
        if self.burn_duration_steps < 1:
            raise ValueError("burn_duration_steps must be at least 1")
        if self.firebreak_width < 1:
            raise ValueError("firebreak_width must be at least 1")

    @property
    def ignition(self) -> tuple[int, int]:
        r = self.grid_size // 2 if self.ignition_row is None else self.ignition_row
        c = self.grid_size // 2 if self.ignition_col is None else self.ignition_col
        if not (0 <= r < self.grid_size and 0 <= c < self.grid_size):
            raise ValueError("ignition point outside grid")
        return r, c

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "ScenarioConfig":
        known = {f for f in cls.__dataclass_fields__}  # type: ignore[attr-defined]
        unknown = set(data) - known
        if unknown:
            raise ValueError(f"unknown config keys: {sorted(unknown)}")
        cfg = cls(**data)
        cfg.validate()
        return cfg
