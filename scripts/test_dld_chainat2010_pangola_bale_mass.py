import unittest
from decimal import Decimal as D,ROUND_HALF_UP
class Chainat2010PangolaBaleMass(unittest.TestCase):
    def test_nominal_bale_and_cash_scope(self):
        self.assertEqual((25+35+35)*20,1900)
        self.assertEqual(45*5*20,4500)
        self.assertEqual((25+35+35)*23,2185)
        self.assertEqual(45*5*23,5175)
    def test_conditional_lower_accepted_bale_mass(self):
        rnd=lambda x:x.quantize(D(".01"),rounding=ROUND_HALF_UP)
        self.assertEqual(rnd(D("6055")/(95*18)),D("3.54"))
        self.assertEqual(rnd(D("9475")/(225*18)),D("2.34"))
        self.assertNotEqual(D("6055")/(95*18),D("6055")/(95*20))
if __name__=="__main__":unittest.main()
