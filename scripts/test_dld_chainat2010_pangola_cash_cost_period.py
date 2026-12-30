import unittest
from decimal import Decimal as D,ROUND_HALF_UP
class Chainat2010PangolaCashCostPeriod(unittest.TestCase):
    def test_first_year_round_cost_weighting(self):
        a=D("2725");b=D("1665");q=D("500");r=D("700")
        self.assertEqual(a+2*b,D("6055"));self.assertEqual(q+2*r,D("1900"))
        rnd=lambda x:x.quantize(D(".01"),rounding=ROUND_HALF_UP)
        self.assertEqual(rnd((a+2*b)/(q+2*r)),D("3.19"))
        self.assertEqual(rnd((a/q+2*b/r)/3),D("3.40"))
    def test_later_annual_scope(self):
        self.assertEqual(D("1895")*5,D("9475"));self.assertEqual(D("900")*5,D("4500"))
        self.assertEqual((D("9475")/D("4500")).quantize(D(".01"),rounding=ROUND_HALF_UP),D("2.11"))
if __name__=="__main__":unittest.main()
