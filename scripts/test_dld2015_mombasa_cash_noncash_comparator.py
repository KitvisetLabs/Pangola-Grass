import unittest
from decimal import Decimal as D
class MombasaCashNoncashComparator(unittest.TestCase):
    def test_assessed_cost_components(self):
        total=D("5962.50")+D("2480")+D("18.60")+D("800")
        self.assertEqual(total,D("9261.10"))
        family=D("500")+D("250")+D("4500")+D("312.50")
        self.assertEqual(family,D("5562.50"))
        self.assertEqual(total-family,D("3698.60"))
    def test_revenue_formula_not_cash_collection(self):
        gross=D("24435")*D("2")
        self.assertEqual(gross,D("48870"))
        self.assertEqual(gross-D("9261.10"),D("39608.90"))
if __name__=="__main__":unittest.main()
