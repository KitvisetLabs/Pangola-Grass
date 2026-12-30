import unittest
from decimal import Decimal as D
from dld2008_saraburi_silage_revenue_acceptance import compare
class SilageRevenueTests(unittest.TestCase):
    def test_historical_means_not_matched_sales(self):
        x=compare();self.assertEqual(x["conditional_all_sold_revenue"],D(3993));self.assertEqual(x["unmatched_difference"],D(129));self.assertEqual(x["conditional_buyer_subjective_good_count"],D(3))
    def test_no_paid_grade_or_full_profit(self):
        x=compare()
        for k in ("matched_paid_lot_verified","labor_or_full_profit_verified","buyer_grade_pass_verified"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
