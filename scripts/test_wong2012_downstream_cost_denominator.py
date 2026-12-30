import unittest
from decimal import Decimal as D
def unit_cost(b,q,o):
    if q is None or q<=0 or q>1:return None
    return b/(q*o)
class Wong2012CostDenominatorTests(unittest.TestCase):
    def test_equal_budget_denominator_only(self):
        a,b,c=map(D,("18706.69","12654.31","1272"))
        self.assertEqual((c/D("37.5")),D("33.92"))
        self.assertEqual((a/c).quantize(D(".0001")),D("14.7065"))
        self.assertEqual((b/c).quantize(D(".0001")),D("9.9484"))
        budget=D(1);q=D(".5")
        self.assertEqual((unit_cost(budget,q,c)/unit_cost(budget,q,a)).quantize(D(".0001")),D("14.7065"))
        self.assertIsNone(unit_cost(budget,None,c));self.assertIsNone(unit_cost(budget,D(0),c))
