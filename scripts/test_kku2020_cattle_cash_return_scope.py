import unittest
from decimal import Decimal as D
from kku2020_cattle_cash_return_scope import compare
class CattleCashScopeTests(unittest.TestCase):
    def test_reported_means_not_net_cash(self):
        x=compare();self.assertEqual(x["difference_of_reported_means"],D("8120.15"));self.assertEqual(x["reported_net_cash_return"],D("6818.35"));self.assertEqual(x["unreconciled_difference"],D("1301.80"))
    def test_no_corrected_market_or_profit(self):
        x=compare()
        for k in ("matched_denominators_verified","full_profit_verified","paid_pangola_lot_verified"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
