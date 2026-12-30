import unittest
from decimal import Decimal as D,ROUND_HALF_UP
class Isuwan2016PangolaCPPeriodWeighting(unittest.TestCase):
    def test_group_period_weighting_not_equal_cut(self):
        dm1=list(map(D,["368","414","500","584","590"]));dm4=list(map(D,["155","237","260","263","393"]))
        cp1=list(map(D,["6.24","5.99","6.51","6.52","6.77"]));cp4=list(map(D,["5.56","5.86","6.17","7.16","7.42"]))
        rnd=lambda x:x.quantize(D(".01"),rounding=ROUND_HALF_UP)
        weighted=[rnd((a*c+4*b*d)/(a+4*b)) for a,b,c,d in zip(dm1,dm4,cp1,cp4)]
        equal=[rnd((c+4*d)/5) for c,d in zip(cp1,cp4)]
        self.assertEqual(weighted,list(map(D,["5.81","5.90","6.28","6.93","7.24"])))
        self.assertEqual(equal,list(map(D,["5.70","5.89","6.24","7.03","7.29"])))
        self.assertLess(weighted[3],D("7"));self.assertGreater(equal[3],D("7"))
if __name__=="__main__":unittest.main()
