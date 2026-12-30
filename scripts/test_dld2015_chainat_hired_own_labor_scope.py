import unittest
from fractions import Fraction as F
class ChainatHiredOwnLaborScope(unittest.TestCase):
    def test_hiring_bounds(self):
        n=173;prep=40;plant=37
        self.assertEqual((max(0,prep+plant-n),min(prep,plant)),(0,37))
        self.assertEqual((max(prep,plant),min(n,prep+plant)),(40,77))
        self.assertEqual((n-77,n-40),(96,133))
    def test_own_labor_not_free(self):
        # Independent hypothetical index, not source cash or market rate.
        hired=F(10);own_cash=F(2)
        self.assertLess(own_cash,hired)
        self.assertGreater(own_cash+F(9),hired)
if __name__=="__main__":unittest.main()
