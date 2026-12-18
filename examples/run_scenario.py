"""Run one scenario and print its summary. Usage: python examples/run_scenario.py [name]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from wildfire.scenarios import get_scenario
from wildfire.simulation import run_simulation

name = sys.argv[1] if len(sys.argv) > 1 else "windy"
s = run_simulation(get_scenario(name, seed=42)).summary()
print(f"{s['scenario']}: area={s['area_ha']} ha perimeter={s['perimeter_m']} m "
      f"max_spread={s['max_spread_m']} m ROS={s['rate_of_spread_m_per_min']} m/min "
      f"burned_cells={s['burned_cells']}")
