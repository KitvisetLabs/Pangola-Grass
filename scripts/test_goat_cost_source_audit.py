import unittest,json
from goat_cost_source_audit import DATA,audit
class GoatCostTests(unittest.TestCase):
    def setUp(self):self.data=json.loads(DATA.read_text())
    def test_growth_denominators(self):
        r=audit(self.data);self.assertEqual(r["tmr3_final_minus_initial_kg"],"13.87")
        self.assertEqual(r["tmr3_reported_total_gain_kg"],"15.01")
        self.assertEqual(r["tmr3_adg_times_stated_days_kg"],"8.829")
    def test_cost_denominator(self):
        r=audit(self.data);self.assertEqual(r["tmr3_cost_div_reported_gain_thb_kg"],"17.37")
        self.assertEqual(r["tmr3_printed_cost_per_kg_gain"],"50.51")
    def test_cost_metric_direction(self):
        r=audit(self.data);self.assertEqual(r["tmr3_minus_tmr1_cost_head_thb"],"3.00")
        self.assertEqual(r["tmr3_minus_tmr1_printed_cost_kg_thb"],"-15.91")
    def test_no_economics_or_ration_claim(self):
        r=audit(self.data);self.assertFalse(r["economic_advantage_established"]);self.assertIsNone(r["current_price"]);self.assertIsNone(r["ration_recommendation"])
    def test_bad_source_value(self):
        self.data["selected"]["tmr3_reported_total_gain_kg"]="0"
        with self.assertRaises(ValueError):audit(self.data)
    def test_no_market_invention(self):
        self.data["current_market_observations"].append({"unk":True})
        with self.assertRaises(ValueError):audit(self.data)
if __name__=="__main__":unittest.main()
