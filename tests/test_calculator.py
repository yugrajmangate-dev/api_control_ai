import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from calculator import calculate


class CalculatorTest(unittest.TestCase):
    def test_simple_sums(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)
        self.assertEqual(calculate("-(10 - 4) / 3"), -2)
        self.assertEqual(calculate("2 ** 10"), 1024)

    def test_rejects_huge_or_invalid_input(self):
        for text in ("9**9**9**9", "10**40", "1/0", "2 +", "__import__('os')", "(-8)**0.5", "1+" * 200 + "1"):
            with self.subTest(text), self.assertRaises(ValueError):
                calculate(text)


if __name__ == "__main__":
    unittest.main()
