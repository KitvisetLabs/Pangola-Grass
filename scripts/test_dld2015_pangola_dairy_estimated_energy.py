from decimal import Decimal as D,ROUND_HALF_UP
import unittest
def tdn(cp,nfe,ee,cf):
    return -D("17.2649")+D("1.2120")*D(cp)+D(".8352")*D(nfe)+D("2.4637")*D(ee)+D(".4475")*D(cf)
class PangolaDairyEstimatedEnergyTests(unittest.TestCase):
    def test_displayed_formula_and_rounding(self):
        high=tdn("7.91","52.78","1.55","30.40")
        low=tdn("3.49","48.62","1.15","37.14")
        self.assertEqual(high,D("53.826611"));self.assertEqual(low,D("47.025809"))
        self.assertEqual(high.quantize(D(".01"),rounding=ROUND_HALF_UP),D("53.83"))
        self.assertEqual(low.quantize(D(".01"),rounding=ROUND_HALF_UP),D("47.03"))
    def test_nel_estimator_not_direct_observation(self):
        self.assertEqual((D(".0245")*D("53.81")-D(".12")).quantize(D(".01"),rounding=ROUND_HALF_UP),D("1.20"))
        self.assertEqual((D(".0245")*D("47.03")-D(".12")).quantize(D(".01"),rounding=ROUND_HALF_UP),D("1.03"))
if __name__=="__main__":unittest.main()
