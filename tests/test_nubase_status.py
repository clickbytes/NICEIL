import unittest
from scripts.parse_nubase import parse_line


class NubaseMassStatusTest(unittest.TestCase):
    def test_mass_status_follows_value_status(self):
        base = "001 0000   1n       "
        cases = [
            ("8071.318071", "unmarked_evaluated"),
            ("8071.318#", "estimated_marker"),
            ("".ljust(13), "missing"),
            ("*************", "not_calculable"),
            ("not-a-number", "invalid"),
        ]
        for token, expected in cases:
            with self.subTest(token=token):
                row = parse_line(base + token, 1)
                self.assertEqual(row["mass_excess_source_status"], expected)

    def test_estimated_flag_reads_raw_tokens(self):
        fields = {
            "mass_excess_keV": (18, 31),
            "mass_excess_unc_keV": (31, 42),
            "excitation_keV": (42, 54),
            "excitation_unc_keV": (54, 65),
            "half_life_raw": (69, 78),
        }
        for field, (start, end) in fields.items():
            with self.subTest(field=field):
                chars = list(" " * 209)
                chars[0:3] = "001"
                chars[4:8] = "0000"
                chars[11:16] = "1n   "
                width = end - start
                token = "1#".ljust(width)
                chars[start:end] = token
                row = parse_line("".join(chars), 1)
                self.assertTrue(row["estimated"])

        plain = parse_line("001 0000   1n       1.0".ljust(209), 1)
        self.assertFalse(plain["estimated"])


if __name__ == "__main__":
    unittest.main()
