import unittest
from fractions import Fraction as F
class Taiwan2014PangolaProductionShareTests(unittest.TestCase):
    def test_historical_area_yield_and_share(self):
        a0,y0,p0=3746,75670,283427
        a1,y1,p1=2727,67436,183906
        self.assertEqual(F(a0*y0,1000)-p0,F("32.82"))
        self.assertEqual(F(a1*y1,1000)-p1,F("-8.028"))
        self.assertLess(F(a1,a0),F("0.73"))
        self.assertLess(F(y1,y0),F("0.90"))
        self.assertLess(F(p1,p0),F("0.65"))
        self.assertGreater(F(p0,p0+399496+160240),F("0.33"))
        self.assertLess(F(p1,p1+318205+438675),F("0.20"))
