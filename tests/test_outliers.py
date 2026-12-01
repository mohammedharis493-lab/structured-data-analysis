import unittest
from decimal import Decimal
from outliers import flag_outliers


class OutlierTests(unittest.TestCase):
    def test_strong_outlier_is_advisory(self):
        rows = [(str(i), Decimal(v)) for i, v in enumerate([10, 10, 10, 11, 100])]
        result = flag_outliers(rows)
        self.assertEqual([f.key for f in result], ["4"])
        self.assertEqual(result[0].reason, "REVIEW_ONLY")

    def test_empty_and_duplicates(self):
        self.assertEqual(flag_outliers([]), ())
        with self.assertRaises(ValueError):
            flag_outliers([("x", Decimal(1)), ("x", Decimal(2))])


if __name__ == "__main__":
    unittest.main()
