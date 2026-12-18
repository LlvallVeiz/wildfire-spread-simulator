import unittest
import numpy as np
import _path  # noqa
from wildfire.firebreak import (apply_vertical_firebreak,
                                apply_horizontal_firebreak, apply_suppression)
from wildfire.report import markdown_report, html_report, risk_level, DISCLAIMER
from wildfire.scenarios import get_scenario
from wildfire.simulation import run_simulation

class TestFirebreakReport(unittest.TestCase):
    def test_vertical_firebreak(self):
        a = np.zeros((10, 10), dtype=int)
        self.assertEqual(apply_vertical_firebreak(a, 4, 2), 20)
        self.assertTrue((a[:, 4:6] == 3).all())
    def test_horizontal_firebreak(self):
        a = np.zeros((10, 10), dtype=int)
        self.assertEqual(apply_horizontal_firebreak(a, 3, 1), 10)
    def test_firebreak_outside(self):
        with self.assertRaises(ValueError):
            apply_vertical_firebreak(np.zeros((5,5),int), 99)
    def test_suppression_wets_and_douses(self):
        state = np.zeros((11,11),int); state[5,5] = 1
        moist = np.full((11,11), 0.1)
        n = apply_suppression(state, moist, (5,5), 2)
        self.assertEqual(n, 1)
        self.assertEqual(state[5,5], 2)
        self.assertGreater(moist[5,5], 0.1)
    def test_risk_levels_ordered(self):
        self.assertEqual(risk_level(1, 0.1), "low")
        self.assertEqual(risk_level(500, 10), "extreme")
    def test_markdown_report_contents(self):
        s = [run_simulation(get_scenario("calm")).summary()]
        md = markdown_report(s)
        self.assertIn("calm", md)
        self.assertIn(str(s[0]["area_ha"]), md)
        self.assertIn("Not calibrated", md)
    def test_html_report_contents(self):
        s = [run_simulation(get_scenario("calm")).summary()]
        page = html_report(s)
        self.assertIn("<table", page)
        self.assertIn("calm", page)
    def test_disclaimer_present(self):
        self.assertIn("not for operational", DISCLAIMER.lower())

if __name__ == "__main__":
    unittest.main()
