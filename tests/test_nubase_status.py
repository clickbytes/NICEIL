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


if __name__ == "__main__":
    unittest.main()
