import unittest
from scripts.imme_conversion import imme_b_from_extremes, mirror_delta_b_from_mass_excess


class IMMEConversionTest(unittest.TestCase):
    def test_doublet(self):
        self.assertEqual(imme_b_from_extremes(105, 95, 0.5), 10)
        self.assertEqual(mirror_delta_b_from_mass_excess(105, 95, 0.5, 7, 8), -9)

    def test_triplet(self):
        self.assertEqual(imme_b_from_extremes(110, 90, 1), 10)
        self.assertEqual(mirror_delta_b_from_mass_excess(110, 90, 1, 7, 8), -18)

    def test_ame2026_a3(self):
        self.assertAlmostEqual(mirror_delta_b_from_mass_excess(
            14949.81099, 14931.21892, 0.5, 7288.97108, 8071.31807), 763.75492, places=5)


if __name__ == '__main__':
    unittest.main()
