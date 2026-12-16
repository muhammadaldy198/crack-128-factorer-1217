import unittest

from main import factors


class EntryTest(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(factors(360), "2 2 2 3 3 5")
        self.assertEqual(factors(999999937), "999999937")
        self.assertEqual(factors(1000000016000000063), "1000000007 1000000009")
        self.assertEqual(factors(2**62 - 1), "3 715827883 2147483647")
        self.assertEqual(factors(561), "3 11 17")
        self.assertEqual(factors(3215031751), "151 751 28351")


if __name__ == "__main__":
    unittest.main()
