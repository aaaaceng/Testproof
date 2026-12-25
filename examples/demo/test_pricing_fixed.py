"""The strengthened test: exact values, boundaries, error paths.

Expected values computed by hand from the spec, not by running the code.
"""

import unittest

from pricing import apply_discount


class TestApplyDiscountFixed(unittest.TestCase):
    def test_exact_values(self):
        self.assertEqual(apply_discount(200, 10), 180.0)
        self.assertEqual(apply_discount(99.99, 15), 84.99)
        self.assertEqual(apply_discount(50, 50), 25.0)

    def test_boundaries(self):
        self.assertEqual(apply_discount(100, 0), 100.0)
        self.assertEqual(apply_discount(100, 100), 0.0)

    def test_validation(self):
        with self.assertRaises(ValueError):
            apply_discount(-1, 10)
        with self.assertRaises(ValueError):
            apply_discount(100, -1)
        with self.assertRaises(ValueError):
            apply_discount(100, 101)


if __name__ == "__main__":
    unittest.main()
