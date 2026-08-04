import unittest

from app.price_calculator import calculate_total


class CalculateTotalTests(unittest.TestCase):
    def test_without_discount(self) -> None:
        self.assertEqual(calculate_total(100, 2), 200)

    def test_with_discount(self) -> None:
        self.assertEqual(calculate_total(100, 2, 15), 170)


if __name__ == "__main__":
    unittest.main()
