from decimal import Decimal as D
import unittest
class PangolaIndustrialCapitalOriginTests(unittest.TestCase):
    def test_reported_pooled_grants_not_earned_capital(self):
        grant_each=D("434770")
        self.assertEqual(grant_each*10,D("4347700"))
        earned_capital=None;replacement_cost=None
        self.assertIsNone(earned_capital);self.assertIsNone(replacement_cost)
    def test_separate_public_budget_for_two_sets(self):
        historical_budget=D("2164500")
        self.assertEqual(historical_budget/2,D("1082250"))
        self.assertNotEqual(historical_budget/2,D("434770"))
if __name__=="__main__":unittest.main()
