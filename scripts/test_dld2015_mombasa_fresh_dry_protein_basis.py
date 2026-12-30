import unittest
from decimal import Decimal as D,ROUND_HALF_UP
class MombasaFreshDryProteinBasis(unittest.TestCase):
    def test_row_mass_basis(self):
        dm=list(map(D,["19.6","20.0","21.2","20.6"]))
        cp=list(map(D,["13.0","13.4","12.7","13.2"]))
        asis=[a*b/100 for a,b in zip(dm,cp)]
        self.assertEqual(asis,list(map(D,["2.548","2.68","2.6924","2.7192"])))
        self.assertEqual(sum(asis)/4,D("2.6599"))
        self.assertEqual(D("20.4")*D("13.0")/100,D("2.652"))
    def test_same_historical_fresh_rate_distinct_mass_basis(self):
        hist=D("2");fraction=D(".204")
        self.assertEqual((hist/fraction).quantize(D(".01"),rounding=ROUND_HALF_UP),D("9.80"))
        self.assertNotEqual(hist/fraction,hist)
if __name__=="__main__":unittest.main()
