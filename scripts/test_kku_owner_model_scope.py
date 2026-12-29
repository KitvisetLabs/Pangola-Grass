import unittest,json
from kku_owner_model_scope import audit,DATA
class OwnerScopeTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_counts(self):self.assertEqual(self.r["survey"]["approx_counts"],[66,60,4])
    def test_sales_not_all(self):self.assertEqual(self.r["survey"]["approx_any_sales"],70)
    def test_feed(self):self.assertEqual(self.r["survey"]["approx_any_feed"],126)
    def test_cash(self):self.assertEqual(self.r["survey"]["cash_difference_if_periods_match"],2677.44);self.assertFalse(self.r["survey"]["full_profit_known"])
    def test_model(self):self.assertEqual(self.r["owner_model"]["hay_listed_margin"],3900);self.assertEqual(self.r["owner_model"]["fresh_cost_max_to_equal_hay"],100)
    def test_gross_not_profit(self):self.assertEqual(self.r["owner_model"]["gross_receipts_all_area"],1000000);self.assertFalse(self.r["owner_model"]["actual_performance"])
if __name__=="__main__":unittest.main(verbosity=2)
