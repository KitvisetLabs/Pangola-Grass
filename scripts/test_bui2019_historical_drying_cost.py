from fractions import Fraction as F
import unittest
class Bui2019HistoricalDryingCostTests(unittest.TestCase):
    def test_cost_denominator_and_date(self):
        a,b=F(2475000,3713),F(4500000,3772)
        self.assertEqual(round(a,2),F("666.58"))
        self.assertEqual(round(b),1193)
        self.assertEqual(round(b-a),526)
        self.assertNotEqual(a,2475)
        self.assertNotEqual(b,4500)
        self.assertNotEqual(2006,2016)
