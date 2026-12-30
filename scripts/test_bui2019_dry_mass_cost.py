from fractions import Fraction as F
import unittest
class Bui2019DryMassCostTests(unittest.TestCase):
    def test_conditional_same_lot(self):
        a,b=3713*F(".8835"),3772*F(".8976")
        self.assertEqual(a,F("3280.4355"))
        self.assertEqual(b,F("3385.7472"))
        self.assertEqual(round(F(2475000)/a,3),F("754.473"))
        self.assertEqual(round(F(4500000)/b,3),F("1329.101"))
        self.assertEqual(15000*2,30000)
