"""Named preset scenarios used by the CLI, examples and preview figure."""
from __future__ import annotations
import json
from pathlib import Path
from .config import ScenarioConfig

PRESETS: dict[str, ScenarioConfig] = {
    "calm": ScenarioConfig(name="calm", moisture=0.25, wind_speed_ms=0.0),
    "windy": ScenarioConfig(name="windy", moisture=0.25, wind_speed_ms=8.0,
                            wind_direction_deg=90.0),
    "dry-windy": ScenarioConfig(name="dry-windy", moisture=0.05,
                                wind_speed_ms=10.0, wind_direction_deg=90.0),
    "wet": ScenarioConfig(name="wet", moisture=0.60, wind_speed_ms=2.0),
    "firebreak": ScenarioConfig(name="firebreak", moisture=0.25,
                                wind_speed_ms=8.0, wind_direction_deg=90.0,
                                firebreak_col_offset=8, firebreak_width=2),
    "suppression": ScenarioConfig(name="suppression", moisture=0.15,
                                  wind_speed_ms=6.0, suppression_step=6,
                                  suppression_radius=10),
    "hillside": ScenarioConfig(name="hillside", moisture=0.20,
                               wind_speed_ms=4.0, slope_strength=2.5),
}

def get_scenario(name: str, seed: int | None = None) -> ScenarioConfig:
    if name not in PRESETS:
        raise KeyError(f"unknown scenario {name!r}; choose from {sorted(PRESETS)}")
    cfg = ScenarioConfig.from_dict(PRESETS[name].to_dict())
    if seed is not None:
        cfg.seed = seed
    return cfg

def load_scenario_json(path: str | Path) -> ScenarioConfig:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return ScenarioConfig.from_dict(data)
