from decimal import Decimal as D,ROUND_HALF_UP
import unittest
class HistoricalPriceGroupTests(unittest.TestCase):
    def test_historical_reported_group_bound(self):
        low=(2*D("1.25")+3*D("1.51"))/5
        high=(2*D("1.50")+3*D("1.75"))/5
        self.assertEqual(low,D("1.406"))
        self.assertEqual(high,D("1.65"))
    def test_rounded_mean_does_not_prove_exact_endpoint(self):
        hypothetical=D("1.646")
        self.assertLess(hypothetical,D("1.65"))
        self.assertEqual(hypothetical.quantize(D(".01"),rounding=ROUND_HALF_UP),D("1.65"))
        self.assertEqual((D("1.65")-D("1.645"))*5,D(".025"))
if __name__=="__main__":unittest.main()
