import unittest
from math import comb
from fractions import Fraction as F
class TAS8801LotSamplingScope(unittest.TestCase):
    def test_conditional_selection_not_defect_detection(self):
        n=100;k=20;marked=1
        p=1-F(comb(n-marked,k),comb(n,k))
        self.assertEqual(p,F(1,5))
        self.assertEqual(1-F(comb(99,99),comb(100,99)),F(99,100))
    def test_composite_mean_not_each_bale(self):
        # Synthetic equal masses, not actual lab values.
        a=[F(8),F(12)];b=[F(10),F(10)]
        self.assertEqual(sum(a)/2,sum(b)/2)
        self.assertNotEqual(min(a),min(b))
if __name__=="__main__":unittest.main()
