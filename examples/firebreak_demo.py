"""Show that a firebreak east of ignition protects the eastern side."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from wildfire.scenarios import get_scenario
from wildfire.simulation import run_simulation

windy = run_simulation(get_scenario("windy", seed=42)).summary()
fb = run_simulation(get_scenario("firebreak", seed=42))
s = fb.summary()
east_burned = int(((fb.state[:, 50:] == 1) | (fb.state[:, 50:] == 2)).sum())
print(f"windy area     : {windy['area_ha']} ha")
print(f"firebreak area : {s['area_ha']} ha")
print(f"reduction      : {100*(1-s['area_ha']/windy['area_ha']):.1f}%")
print(f"burned cells east of firebreak: {east_burned}")
