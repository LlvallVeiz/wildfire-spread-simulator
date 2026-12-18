import unittest
import numpy as np
import _path  # noqa
from wildfire.config import ScenarioConfig
from wildfire.simulation import run_simulation
from wildfire.scenarios import get_scenario
from wildfire.grid import state_counts, CellState

def area(name, seed=42):
    return run_simulation(get_scenario(name, seed=seed)).summary()["area_ha"]

class TestSimulation(unittest.TestCase):
    def test_deterministic_same_seed(self):
        a = run_simulation(get_scenario("windy", seed=42))
        b = run_simulation(get_scenario("windy", seed=42))
        self.assertTrue(np.array_equal(a.state, b.state))
    def test_different_seed_differs(self):
        a = run_simulation(get_scenario("windy", seed=1))
        b = run_simulation(get_scenario("windy", seed=2))
        self.assertFalse(np.array_equal(a.state, b.state))
    def test_cell_conservation(self):
        r = run_simulation(get_scenario("calm"))
        self.assertEqual(sum(state_counts(r.state).values()), 80 * 80)
    def test_fire_spreads_beyond_ignition(self):
        self.assertGreater(area("calm"), 10.0)
    def test_wind_shifts_centroid_east(self):
        calm = run_simulation(get_scenario("calm")).summary()
        windy = run_simulation(get_scenario("windy")).summary()
        self.assertGreater(windy["centroid_col"], calm["centroid_col"] + 3)
    def test_west_wind_shifts_centroid_west(self):
        cfg = get_scenario("windy"); cfg.wind_direction_deg = 270.0
        s = run_simulation(cfg).summary()
        self.assertLess(s["centroid_col"], 40 - 3)
    def test_dry_windy_burns_more_than_calm(self):
        self.assertGreater(area("dry-windy"), area("calm"))
    def test_high_moisture_reduces_area(self):
        dry = np.mean([area("calm", seed=s) for s in range(3)])
        wet_cfg = [get_scenario("calm", seed=s) for s in range(3)]
        for c in wet_cfg:
            c.moisture = 0.65
        wet = np.mean([run_simulation(c).summary()["area_ha"] for c in wet_cfg])
        self.assertLess(wet, dry * 0.6)
    def test_firebreak_reduces_area_vs_windy(self):
        self.assertLess(area("firebreak"), area("windy") * 0.75)
    def test_firebreak_cells_never_burn(self):
        r = run_simulation(get_scenario("firebreak"))
        self.assertEqual(int((r.state[:, 48:50] == CellState.FIREBREAK).sum()), 160)
        east = r.state[:, 50:]
        self.assertEqual(int(((east == 1) | (east == 2)).sum()), 0)
    def test_area_history_monotonic(self):
        r = run_simulation(get_scenario("windy"))
        h = r.area_history_ha
        self.assertTrue(all(b >= a for a, b in zip(h, h[1:])))
    def test_history_length_matches_steps(self):
        r = run_simulation(get_scenario("calm"))
        self.assertEqual(len(r.area_history_ha), r.steps_run)
    def test_summary_keys(self):
        s = run_simulation(get_scenario("calm")).summary()
        for k in ("area_ha", "perimeter_m", "rate_of_spread_m_per_min",
                  "max_spread_m", "burned_cells"):
            self.assertIn(k, s)
    def test_small_grid_runs(self):
        cfg = ScenarioConfig(grid_size=15, steps=8, seed=5)
        r = run_simulation(cfg)
        self.assertEqual(r.state.shape, (15, 15))
    def test_suppression_extinguishes_some(self):
        r = run_simulation(get_scenario("suppression"))
        self.assertGreater(r.extinguished_by_suppression, 0)

if __name__ == "__main__":
    unittest.main()
