import unittest
from fractions import Fraction as F
class Taiwan2024PangolaValuationBasisTests(unittest.TestCase):
    def test_nominal_accounting_not_matched_sale(self):
        qty,price,value=201544,1080,217667
        self.assertEqual(F(qty*price,1000)-value,F("0.52"))
        self.assertEqual(F(297848*1330,1000)-396138,F("-0.16"))
        self.assertEqual(F(459303*1641,1000)-753497,F("219.223"))
        self.assertLess(F(value,value+396138+753497),F("0.16"))
        self.assertGreater(F(qty,qty+297848+459303),F("0.21"))
        self.assertGreater(F(qty,188808),1)
        self.assertLess(F(value,987464),F("0.23"))
