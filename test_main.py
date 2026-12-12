import unittest
from main import simulate, RADIUS


class TestShots(unittest.TestCase):
    def test_five_distances(self):
        for distance, speed in [(4, 7.2), (6, 8.4), (3, 6.5), (7, 9), (5, 7.8)]:
            self.assertTrue(simulate(52, speed, distance)["made"])

    def test_misses(self):
        self.assertEqual(simulate(25, 5, 5)["result"], "Too low")
        self.assertEqual(simulate(52, 7, 5)["result"], "Short")
        self.assertEqual(simulate(52, 9, 5)["result"], "Long")

    def test_path(self):
        for angle in range(25, 76):
            for speed in range(5, 12):
                shot = simulate(angle, speed, 5)
                self.assertEqual(shot["path"][0], [0, 2])
                self.assertAlmostEqual(shot["path"][-1][1], RADIUS)
                self.assertTrue(all(y <= shot["peak"] for x, y in shot["path"]))

    def test_invalid_input(self):
        for speed in (0, float("nan"), 12):
            with self.assertRaises(ValueError):
                simulate(52, speed, 5)
