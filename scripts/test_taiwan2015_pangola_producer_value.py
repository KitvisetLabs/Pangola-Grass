import unittest
from fractions import Fraction as F
class Taiwan2015PangolaProducerValueTests(unittest.TestCase):
    def test_reported_valuation_not_cash_receipts(self):
        qty,price,value=188808,5230,987464
        self.assertEqual(F(qty*price,1000),F("987465.84"))
        self.assertEqual(F(qty*price,1000)-value,F("1.84"))
        self.assertEqual(987464+341455+487660,1816579)
        self.assertGreater(F(value,1816579),F("0.54"))
        self.assertLess(F(qty,qty+291842+412692),F("0.22"))
