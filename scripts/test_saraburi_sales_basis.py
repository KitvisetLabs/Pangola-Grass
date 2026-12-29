import unittest,json
from saraburi_sales_basis import audit,DATA
class SaraburiSalesTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_product_means(self):self.assertEqual(self.r["implied_revenue_product_of_means"],3993)
    def test_revenue_gap(self):self.assertEqual(self.r["reported_minus_implied"],129)
    def test_cost_mean(self):self.assertEqual(self.r["mean_listed_cost"],2498)
    def test_revenue_cost(self):self.assertEqual(self.r["reported_revenue_minus_listed_cost"],1624);self.assertFalse(self.r["full_profit_known"])
    def test_min(self):self.assertEqual(self.r["abstract_min_gap"],3.17)
    def test_max(self):self.assertEqual(self.r["abstract_max_gap"],.12)
if __name__=="__main__":unittest.main(verbosity=2)
