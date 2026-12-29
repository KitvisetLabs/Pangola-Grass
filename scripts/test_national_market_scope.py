import unittest,json
from national_market_scope import audit,DATA
class NationalScopeTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_aggregate(self):self.assertEqual(self.r["aggregate_value_per_reported_kg"],1.5140)
    def test_mean(self):self.assertEqual(self.r["mean_sales_rounded_gap"],0)
    def test_area_decrease(self):self.assertAlmostEqual(self.r["area_change_2007_09_pct"],-40.36)
    def test_share(self):self.assertAlmostEqual(self.r["pangola_share_pct"],54.95)
    def test_top_six(self):self.assertAlmostEqual(self.r["top_six_share_of_pangola_pct"],52.90)
    def test_scope(self):self.assertFalse(self.r["pangola_price_known"]);self.assertFalse(self.r["current_market_known"])
if __name__=="__main__":unittest.main(verbosity=2)
