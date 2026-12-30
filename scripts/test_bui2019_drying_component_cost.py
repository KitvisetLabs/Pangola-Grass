from fractions import Fraction as F
import unittest
class Bui2019DryingComponentCostTests(unittest.TestCase):
    def test_component_cost_denominator(self):
        a,b=F(1500000,3772),F(3000000,3772)
        self.assertEqual(a/(a+b),F(1,3))
        self.assertEqual(round(a,3),F("397.667"))
        self.assertEqual(round(b,3),F("795.334"))
        self.assertEqual(a+b,F(4500000,3772))
        self.assertGreater(b,F(2475000,3713))
