import unittest,json
from historical_digestible_cp import DATA,study_summary,normalized_digestible_cp_kg
class StudyTests(unittest.TestCase):
    def setUp(self):self.source=json.loads(DATA.read_text())
    def test_exact_normalized_mass(self):
        r=study_summary(self.source)
        self.assertEqual(r["normalized_45_day_kg"],"6.484154")
        self.assertEqual(r["normalized_82_day_kg"],"1.237856")
        self.assertEqual(r["absolute_difference_kg"],"5.246298")
    def test_unknown_market(self):
        r=study_summary(self.source)
        self.assertIsNone(r["current_price"]);self.assertIsNone(r["current_lot_cp"]);self.assertIsNone(r["current_cost_per_digestible_cp_kg"])
    def test_bad_percent(self):
        for invalid in (True,-1,101,"NaN"):
            with self.assertRaises(ValueError):normalized_digestible_cp_kg({"cp_pct_dm":invalid,"cp_digest_pct":60})
    def test_zero_cp(self):
        self.assertEqual(normalized_digestible_cp_kg({"cp_pct_dm":0,"cp_digest_pct":0}),0)
    def test_wrong_age(self):
        self.source["selected_facts"][1]["age_days"]=45
        with self.assertRaises(ValueError):study_summary(self.source)
    def test_observation_contamination(self):
        self.source["local_lot_observations"].append({"unexpected":True})
        with self.assertRaises(ValueError):study_summary(self.source)
if __name__=="__main__":unittest.main()
