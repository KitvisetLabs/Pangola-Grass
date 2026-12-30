import unittest
from decimal import Decimal as D
from kku2007_grower_all_sold_counterexample import compare
class AllSoldTests(unittest.TestCase):
    def test_conditional_product_and_not_reported_income(self):
        x=compare();self.assertEqual(x["conditional_fresh_mass"],D("20239.8132"));self.assertEqual(x["hypothetical_all_fresh_sold_gross_low"],D("39062.839476"));self.assertEqual(x["hypothetical_all_fresh_sold_gross_high"],D("51004.329264"));self.assertIs(x["cash_income_below_both"],True)
    def test_evidence_boundary(self):
        x=compare()
        for k in ("actual_sold_mass_verified","actual_paid_lot","mean_product_is_mean_total"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
