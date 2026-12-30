import unittest
from decimal import Decimal as D
from kku2007_grower_cash_scope import compare
class GrowerCashTests(unittest.TestCase):
    def test_conditional_comparison(self):
        x=compare();self.assertEqual(x["conditional_cash_difference"],D("2677.44"));self.assertEqual(x["conditional_cash_income_cost"].quantize(D(".01")),D("1.63"))
    def test_mixed_use_denominator(self):
        x=compare();self.assertEqual(x["reported_categories_sum"],D("100.0"));self.assertEqual(x["reported_any_sales_use_pct"],D("53.9"))
    def test_not_profit_or_matched_lot(self):
        x=compare()
        for k in ("cost_period_explicit","actual_paid_lot","full_economic_profit"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
