"""Verify the synthetic examples for R_HUONG and R_LOP."""

import unittest

from checks import rule_huong, rule_lop


class RuleExamples(unittest.TestCase):
    def test_r_huong(self):
        cases = (
            ("H1", "Car", 1.8, 3.5, ["E1"]),
            ("H2", "Car", 4.2, 1.8, []),
            ("H3", "Pedestrian", 0.6, 0.5, []),
        )
        for name, vehicle_class, length, width, expected in cases:
            with self.subTest(name=name):
                box = {"cls": vehicle_class, "l": length, "w": width}
                self.assertEqual(rule_huong(box, None), expected)

    def test_r_lop(self):
        cases = (
            ("L1", "Cyclist", 4.2, 2.0, ["E4"]),
            ("L2", "Car", 2.3, 1.6, ["E4"]),
            ("L3", "Cyclist", 1.8, 0.8, []),
            ("L4", "Car", 4.2, 1.8, []),
        )
        for name, vehicle_class, length, width, expected in cases:
            with self.subTest(name=name):
                box = {"cls": vehicle_class, "l": length, "w": width}
                self.assertEqual(rule_lop(box, None), expected)


if __name__ == "__main__":
    unittest.main()
