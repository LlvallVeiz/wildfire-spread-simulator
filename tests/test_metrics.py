import unittest
import numpy as np
import _path  # noqa
from wildfire import metrics
from wildfire.grid import state_counts

def grid_with(cells, n=5):
    a = np.zeros((n, n), dtype=int)
    for r, c in cells:
        a[r, c] = 2
    return a

class TestMetrics(unittest.TestCase):
    def test_area_one_cell(self):
        self.assertAlmostEqual(metrics.area_hectares(grid_with([(2,2)]), 100.0), 1.0)
    def test_area_empty(self):
        self.assertEqual(metrics.area_hectares(grid_with([]), 30.0), 0.0)
    def test_perimeter_one_cell(self):
        self.assertEqual(metrics.perimeter_m(grid_with([(2,2)]), 30.0), 120.0)
    def test_perimeter_two_adjacent(self):
        self.assertEqual(metrics.perimeter_m(grid_with([(2,2),(2,3)]), 30.0), 180.0)
    def test_perimeter_full_grid(self):
        a = np.full((5,5), 2)
        self.assertEqual(metrics.perimeter_m(a, 30.0), 600.0)
    def test_centroid(self):
        r, c = metrics.centroid(grid_with([(0,0),(0,2)]))
        self.assertEqual((r, c), (0.0, 1.0))
    def test_max_spread(self):
        self.assertAlmostEqual(
            metrics.max_spread_m(grid_with([(2,5-1)]), (2,2), 30.0), 60.0)
    def test_ros(self):
        self.assertAlmostEqual(
            metrics.rate_of_spread_m_per_min(grid_with([(2,4)]), (2,2), 30.0, 10.0), 6.0)
    def test_ros_bad_minutes(self):
        with self.assertRaises(ValueError):
            metrics.rate_of_spread_m_per_min(grid_with([(2,4)]), (2,2), 30.0, 0)
    def test_extent(self):
        ext = metrics.directional_extent_cells(grid_with([(1,2),(2,5-1)]), (2,2))
        self.assertEqual(ext["north"], 1)
        self.assertEqual(ext["east"], 2)
    def test_state_counts_conservation(self):
        a = grid_with([(0,0),(1,1)]); a[2,2] = 1; a[3,3] = 3
        self.assertEqual(sum(state_counts(a).values()), 25)

if __name__ == "__main__":
    unittest.main()
