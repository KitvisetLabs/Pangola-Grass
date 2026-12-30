import unittest
from decimal import Decimal as D
class MombasaSeedSupportOpportunityScope(unittest.TestCase):
    def test_opportunity_base_algebra(self):
        rate=D(".0075");assessed=D("18.60")
        self.assertEqual(assessed/rate,D("2480"))
        self.assertEqual((D("2480")+D("400"))*rate,D("21.6000"))
        self.assertEqual((D("2480")-D("200"))*rate,D("17.1000"))
    def test_assessed_seed_cost_not_payment(self):
        paid_seed=None
        assessed_seed=D("200")
        self.assertIsNone(paid_seed)
        self.assertGreater(assessed_seed,0)
if __name__=="__main__":unittest.main()
