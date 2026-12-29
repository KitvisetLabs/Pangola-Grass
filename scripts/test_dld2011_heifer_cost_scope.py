import json,unittest
from dld2011_heifer_cost_scope import audit,incremental_cost_condition,DATA
class HeiferTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_cost(self):
        a=audit(self.d);self.assertEqual((a["p"]["listed_cost"],a["r"]["listed_cost"]),(13398,13165))
    def test_reported_margin(self):
        a=audit(self.d);self.assertEqual(a["published_gap"],665);self.assertAlmostEqual(a["approx_partial_margin_gap"],665.1)
    def test_daily_product(self):
        a=audit(self.d);self.assertAlmostEqual(a["p"]["daily_product"],9398.4);self.assertAlmostEqual(a["r"]["daily_product"],9165.39)
    def test_omitted_cost_counterexample(self):
        self.assertEqual(incremental_cost_condition(self.d,665),0);self.assertEqual(incremental_cost_condition(self.d,700),-35)
    def test_no_real_profit(self):
        a=audit(self.d);self.assertFalse(a["full_profit_known"]);self.assertFalse(a["actual_sale_verified"])
if __name__=="__main__":unittest.main()
