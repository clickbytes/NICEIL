import hashlib
import unittest
from decimal import Decimal, getcontext

from scripts.e02_semf_benchmark import ME_H, ME_N, U, split


class E02ConversionTest(unittest.TestCase):
    def test_float_and_independent_decimal_round_trip(self):
        getcontext().prec = 40
        cases = [(2, 2, 20.0), (6, 8, 60.125), (8, 20, 100.75)]
        for z, n, binding in cases:
            pred = z * ME_H + n * ME_N - binding - (z+n) * U
            recovered = z * ME_H + n * ME_N - (z+n) * U - pred
            self.assertLess(abs(recovered-binding), 1e-10)
            dz, dn, db = Decimal(z), Decimal(n), Decimal(str(binding))
            dm = dz*Decimal("7.28897108") + dn*Decimal("8.07131807") - db - (dz+dn)*Decimal("931.49410372")
            dback = dz*Decimal("7.28897108") + dn*Decimal("8.07131807") - (dz+dn)*Decimal("931.49410372") - dm
            self.assertEqual(dback, db)
            self.assertLess(abs(Decimal(str(pred))-dm), Decimal("1e-9"))

    def test_hydrogen_and_neutron_split(self):
        self.assertAlmostEqual(ME_H, 7288.97108/1000)
        self.assertAlmostEqual(ME_N, 8071.31807/1000)
        expected = "train" if int(hashlib.sha256(b"NICEIL-E02-v1|8").hexdigest(),16)%10 <= 5 else "validation" if int(hashlib.sha256(b"NICEIL-E02-v1|8").hexdigest(),16)%10 <= 7 else "test"
        self.assertEqual(split(8), expected)


if __name__ == "__main__":
    unittest.main()
