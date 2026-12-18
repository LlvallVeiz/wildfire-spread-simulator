import unittest
import _path  # noqa
from wildfire.config import ScenarioConfig

class TestConfig(unittest.TestCase):
    def test_defaults_valid(self):
        ScenarioConfig().validate()
    def test_ignition_centre(self):
        self.assertEqual(ScenarioConfig(grid_size=80).ignition, (40, 40))
    def test_ignition_custom(self):
        cfg = ScenarioConfig(grid_size=10, ignition_row=2, ignition_col=3)
        self.assertEqual(cfg.ignition, (2, 3))
    def test_ignition_outside(self):
        with self.assertRaises(ValueError):
            _ = ScenarioConfig(grid_size=10, ignition_row=10).ignition
    def test_bad_moisture(self):
        with self.assertRaises(ValueError):
            ScenarioConfig(moisture=1.5).validate()
    def test_bad_grid(self):
        with self.assertRaises(ValueError):
            ScenarioConfig(grid_size=3).validate()
    def test_bad_wind(self):
        with self.assertRaises(ValueError):
            ScenarioConfig(wind_speed_ms=-1).validate()
    def test_roundtrip_dict(self):
        cfg = ScenarioConfig(name="x", seed=7)
        self.assertEqual(ScenarioConfig.from_dict(cfg.to_dict()).seed, 7)
    def test_unknown_key_rejected(self):
        with self.assertRaises(ValueError):
            ScenarioConfig.from_dict({"nope": 1})

if __name__ == "__main__":
    unittest.main()
