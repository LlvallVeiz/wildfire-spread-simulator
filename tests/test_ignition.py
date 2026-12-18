import unittest
import _path  # noqa
from wildfire.ignition import ignition_probability, MAX_P
from wildfire.wind import Wind

class TestIgnition(unittest.TestCase):
    def p(self, **kw):
        base = dict(base=0.55, fuel_load=0.8, moisture=0.25,
                    wind=Wind(0, 90), d_row=0, d_col=1)
        base.update(kw)
        return ignition_probability(**base)
    def test_in_unit_range(self):
        self.assertTrue(0 <= self.p() <= MAX_P)
    def test_self_is_zero(self):
        self.assertEqual(self.p(d_row=0, d_col=0), 0.0)
    def test_wetter_is_lower(self):
        self.assertGreater(self.p(moisture=0.05), self.p(moisture=0.6))
    def test_more_fuel_is_higher(self):
        self.assertGreater(self.p(fuel_load=1.0), self.p(fuel_load=0.2))
    def test_downwind_higher_than_upwind(self):
        w = Wind(8, 90)
        self.assertGreater(self.p(wind=w, d_col=1), self.p(wind=w, d_col=-1))
    def test_diagonal_lower_than_orthogonal(self):
        self.assertGreater(self.p(d_row=0, d_col=1), self.p(d_row=1, d_col=1))
    def test_clipped(self):
        self.assertLessEqual(self.p(base=1.0, fuel_load=1.2, moisture=0.0,
                                    wind=Wind(30, 90)), MAX_P)
    def test_slope_boost(self):
        self.assertGreater(self.p(slope=1.5), self.p(slope=1.0))

if __name__ == "__main__":
    unittest.main()
