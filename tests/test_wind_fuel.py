import unittest
import numpy as np
import _path  # noqa
from wildfire.wind import Wind, wind_factor, compass_label
from wildfire.fuel import (make_fuel_map, make_moisture_map,
                           fuel_factor, moisture_factor)
from wildfire.terrain import make_elevation, slope_factor

class TestWindFuel(unittest.TestCase):
    def test_calm_factor_one(self):
        self.assertEqual(wind_factor(Wind(0, 90), 0, 1), 1.0)
    def test_downwind_boosted(self):
        self.assertGreater(wind_factor(Wind(8, 90), 0, 1), 1.5)
    def test_upwind_damped(self):
        self.assertLess(wind_factor(Wind(8, 90), 0, -1), 1.0)
    def test_crosswind_near_one(self):
        self.assertAlmostEqual(wind_factor(Wind(8, 90), 1, 0), 1.0, places=6)
    def test_compass(self):
        self.assertEqual(compass_label(90), "E")
        self.assertEqual(compass_label(0), "N")
        self.assertEqual(compass_label(270), "W")
    def test_fuel_map_deterministic(self):
        a, b = make_fuel_map(20, 1), make_fuel_map(20, 1)
        self.assertTrue(np.array_equal(a, b))
    def test_fuel_map_range(self):
        a = make_fuel_map(30, 2)
        self.assertGreaterEqual(a.min(), 0.05)
        self.assertLessEqual(a.max(), 1.5)
    def test_moisture_map_range(self):
        a = make_moisture_map(30, 2, 0.9)
        self.assertTrue(((a >= 0) & (a <= 1)).all())
    def test_moisture_factor_decreases(self):
        self.assertGreater(moisture_factor(0.1), moisture_factor(0.6))
    def test_fuel_factor_increases_then_caps(self):
        self.assertLess(fuel_factor(0.2), fuel_factor(0.8))
        self.assertEqual(fuel_factor(5.0), fuel_factor(1.2))
    def test_elevation_shape(self):
        self.assertEqual(make_elevation(15, 3).shape, (15, 15))
    def test_slope_uphill_boosts(self):
        elev = np.zeros((3, 3)); elev[1, 2] = 30.0
        self.assertGreater(slope_factor(elev, 1, 1, 1, 2, 30.0, 2.0), 1.0)
        self.assertLess(slope_factor(elev, 1, 2, 1, 1, 30.0, 2.0), 1.0)
    def test_slope_zero_strength(self):
        elev = np.ones((3, 3)) * 100
        self.assertEqual(slope_factor(elev, 1, 1, 1, 2, 30.0, 0.0), 1.0)

if __name__ == "__main__":
    unittest.main()
