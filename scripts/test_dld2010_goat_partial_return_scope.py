import unittest
from decimal import Decimal as D
from dld2010_goat_partial_return_scope import compare
class GoatPartialReturnTests(unittest.TestCase):
    def test_historical_partial_return_arithmetic(self):
        x=compare();self.assertEqual(x["computed_partial_returns"],x["reported_partial_returns"]);self.assertEqual(x["difference_last_two"],D("14.58"))
    def test_illustrative_omitted_cost_reversal(self):
        x=compare();self.assertEqual(x["illustrative_incremental_omitted_cost_15"],D("-.42"));self.assertLess(x["illustrative_incremental_omitted_cost_15"],0)
    def test_no_full_profit_or_paid_lot(self):
        x=compare()
        for k in ("full_profit_verified","actual_paid_pangola_lot","feeding_recommendation"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
