import unittest,json
from kalasin_historical_economics import summarize,DATA
class StudyTests(unittest.TestCase):
    def setUp(self):self.source=json.loads(DATA.read_text())
    def test_profit_reconciles(self):
        r=summarize(self.source)["historical_descriptive"]
        self.assertEqual(r["rainfed"]["arithmetic_profit_thb_ha"],"57608.69")
        self.assertEqual(r["intensive_bundle"]["arithmetic_profit_thb_ha"],"588887.19")
    def test_cost_per_reported_dry_kg(self):
        r=summarize(self.source)["historical_descriptive"]
        self.assertEqual(r["rainfed"]["arithmetic_cost_thb_per_reported_kg_dm"],"3.63")
        self.assertEqual(r["intensive_bundle"]["arithmetic_cost_thb_per_reported_kg_dm"],"1.00")
    def test_area_normalization(self):
        r=summarize(self.source)["historical_descriptive"]
        self.assertEqual(r["rainfed"]["reported_dm_kg_per_rai"],"1596.8")
        self.assertEqual(r["intensive_bundle"]["reported_dm_kg_per_rai"],"9174.4")
    def test_unknown_water_and_current(self):
        r=summarize(self.source)
        for k in ("current_price","current_net_profit","marginal_water_productivity_kg_m3","water_value_thb_m3"):self.assertIsNone(r[k])
    def test_water_invention_rejected(self):
        self.source["metered_supplemental_water_m3_ha"]=1
        with self.assertRaises(ValueError):summarize(self.source)
    def test_tampered_profit(self):
        self.source["selected_pangola_facts"][0]["reported_profit_kthb_ha"]="1"
        with self.assertRaises(ValueError):summarize(self.source)
    def test_no_local_observation(self):
        self.source["local_field_observations"].append({"unexpected":True})
        with self.assertRaises(ValueError):summarize(self.source)
if __name__=="__main__":unittest.main()
