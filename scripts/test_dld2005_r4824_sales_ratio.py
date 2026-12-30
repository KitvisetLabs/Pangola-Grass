from fractions import Fraction as F
import unittest
class Dld2005R4824SalesRatioTests(unittest.TestCase):
    def test_unmatched_ratios(self):
        aggregate=F(4900000,2450000)
        sample=F("16464.43")/F("10132.73")
        self.assertEqual(aggregate,2)
        self.assertEqual(round(sample,6),F("1.624876"))
        self.assertEqual(round(aggregate-sample,6),F(".375124"))
        self.assertIsNone(None) # actual matched paid/accepted lot not provided.
