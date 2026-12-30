from fractions import Fraction as F
import unittest
class Dld2005SeedAreaWeightingTests(unittest.TestCase):
    def test_cost_ratio_rounding(self):
        farm=list(map(F,"14303.77 14306.66 6509.80 11372.73 24778.50 15437.33".split()))
        rai=list(map(F,"2675.65 3050.14 2784.94 4889.21 5309.68 992.42".split()))
        self.assertEqual([round(a/b,1) for a,b in zip(farm,rai)],list(map(F,"5.3 4.7 2.3 2.3 4.7 15.6".split())))
        e=F(".005")
        self.assertLess((farm[0]+e)/(rai[0]-e),F("5.35"))
        self.assertGreater((farm[1]-e)/(rai[1]+e),F("4.65"))
