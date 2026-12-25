"""The hollow AI-written test: green, and verifies almost nothing."""

import unittest

from pricing import apply_discount


class TestApplyDiscountHollow(unittest.TestCase):
    def test_discount(self):
        result = apply_discount(200, 10)
        self.assertIsNotNone(result)
        self.assertIsInstance(result, float)

    def test_discount_various(self):
        for price, percent in [(100, 0), (99.99, 15), (50, 50)]:
            self.assertTrue(apply_discount(price, percent) is not None)


if __name__ == "__main__":
    unittest.main()
