import unittest,json
from silage_additive_source_audit import DATA,audit
class StudyTests(unittest.TestCase):
    def setUp(self):self.data=json.loads(DATA.read_text())
    def test_abstract_table_discrepancy(self):
        self.assertEqual(audit(self.data)["lactate_table_minus_abstract_pp"],"0.27")
    def test_general_ph_claim_counterexample(self):
        self.assertTrue(audit(self.data)["ph_row_exceeds_prose_limit"])
    def test_butyrate_claim_counterexample(self):
        self.assertTrue(audit(self.data)["butyrate_row_exceeds_discussion_limit"])
    def test_no_release_or_recommendation(self):
        r=audit(self.data)
        self.assertFalse(r["current_feed_safety_verified"]);self.assertFalse(r["release_authorized"])
        self.assertIsNone(r["current_price"]);self.assertIsNone(r["recommended_additive"])
    def test_invalid(self):
        self.data["selected"]["ph_other_additive_row"]="NaN"
        with self.assertRaises(ValueError):audit(self.data)
    def test_no_actual_observations(self):
        self.data["current_market_observations"].append({"unknown":True})
        with self.assertRaises(ValueError):audit(self.data)
if __name__=="__main__":unittest.main()
