"""Compare the four headline scenarios with the same seed."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from wildfire.scenarios import get_scenario
from wildfire.simulation import run_simulation
from wildfire.report import risk_level

for name in ["calm", "windy", "dry-windy", "firebreak"]:
    s = run_simulation(get_scenario(name, seed=42)).summary()
    print(f"{name:10s} area={s['area_ha']:7.2f} ha  ROS={s['rate_of_spread_m_per_min']:.2f} m/min  "
          f"centroid_col={s['centroid_col']:.2f}  risk={risk_level(s['area_ha'], s['rate_of_spread_m_per_min'])}")
