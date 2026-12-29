import unittest,json
from split_nitrogen_audit import DATA,audit
class SplitTests(unittest.TestCase):
    def setUp(self):self.data=json.loads(DATA.read_text())
    def test_negative_positive_and_null_group(self):
        rows=audit(self.data)["selected_contrasts"]
        self.assertEqual([r["split_minus_single_kg_rai"] for r in rows],[-117,317,-20])
        self.assertEqual([r["different_printed_group"] for r in rows],[True,True,False])
    def test_counterexample(self):self.assertFalse(audit(self.data)["all_selected_split_greater"])
    def test_no_rate_or_current_price(self):
        r=audit(self.data);self.assertIsNone(r["current_price"]);self.assertIsNone(r["recommended_rate"]);self.assertFalse(r["field_effect_verified"])
    def test_duplicate(self):
        self.data["selected_matched_pairs"].append(self.data["selected_matched_pairs"][0])
        with self.assertRaises(ValueError):audit(self.data)
    def test_invalid_value(self):
        self.data["selected_matched_pairs"][0]["single_dm_kg_rai"]=False
        with self.assertRaises(ValueError):audit(self.data)
    def test_no_field_invention(self):
        self.data["local_field_observations"].append({"claim":True})
        with self.assertRaises(ValueError):audit(self.data)
if __name__=="__main__":unittest.main()
