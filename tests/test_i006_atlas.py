import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import i006_disagreement_atlas as atlas


class I006SyntheticTests(unittest.TestCase):
    def test_separation_energy_and_missing_stencil(self):
        masses = {(2, 2): Decimal("100"), (2, 1): Decimal("50")}
        self.assertEqual(atlas.sep(masses, 2, 2, 0, -1, Decimal("7")), Decimal("-43"))
        self.assertIsNone(atlas.sep(masses, 2, 2, -1, 0, Decimal("7")))

    def test_classification_preserves_missing_and_zero(self):
        self.assertEqual(atlas.sign_class(Decimal(1), Decimal(2)), "both_positive")
        self.assertEqual(atlas.sign_class(Decimal(1), Decimal(0)), "FRDM_only_positive")
        self.assertEqual(atlas.sign_class(Decimal(0), Decimal(-1)), "both_nonpositive")
        self.assertEqual(atlas.sign_class(None, Decimal(1)), "unavailable")

    def test_parity_and_asymmetry_bins(self):
        self.assertEqual(atlas.parity(2, 4), "even-even")
        self.assertEqual(atlas.parity(2, 3), "even-odd")
        self.assertEqual(atlas.asymmetry_bin(Decimal("0")), "[0.0,0.1)")
        self.assertEqual(atlas.asymmetry_bin(Decimal("1")), "[0.9,1.0]")
        self.assertEqual(atlas.asymmetry_bin(None), "undefined")

    def test_edge_distance_counts_missing_and_exterior(self):
        domain = {(0,0),(0,1),(1,0),(1,1)}
        d = atlas.distance_map(domain, domain)
        self.assertEqual(d[(0,0)], 1)
        d = atlas.distance_map(domain, {(0,0),(0,1),(1,0)})
        self.assertEqual(d[(1,1)], 0)
        self.assertEqual(d[(0,0)], 1)

    def test_atomic_mass_mirror_binding_sign_and_rest_mass_term(self):
        # Z<N gives Tz=+1/2 for the first key; omitting m_H-m_n would give -300 keV.
        self.assertEqual(atlas.mirror_binding_delta(Decimal("300"), Decimal("0.5")),
                         Decimal("482.34699"))
        self.assertIsNone(atlas.mirror_binding_delta(None, Decimal("0.5")))


if __name__ == "__main__":
    unittest.main()
