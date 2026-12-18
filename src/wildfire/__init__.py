"""Educational wildfire spread simulator (cellular, seeded, simplified)."""
from .config import ScenarioConfig
from .simulation import SimulationResult, run_simulation
from .scenarios import PRESETS, get_scenario
from .grid import CellState

__version__ = "0.1.0"
__all__ = ["ScenarioConfig", "SimulationResult", "run_simulation",
           "PRESETS", "get_scenario", "CellState", "__version__"]
