import json,unittest
from copy import deepcopy
from dld_cluster_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_concentration(self):self.assertEqual(audit(self.d)["sample_share_36_45_pct"],71.69)
    def test_cp_counterexample(self):self.assertEqual(audit(self.d)["last_cp_delta_pp"],0.3)
    def test_boundary(self):self.assertTrue(audit(self.d)["interval_boundary_overlap"])
    def test_prediction_not_observation(self):self.assertEqual(audit(self.d)["ddm_observed_minus_printed_prediction"],4.31)
    def test_invalid_sample(self):
        d=deepcopy(self.d);d["age_36_45_count"]=1202
        with self.assertRaises(ValueError):audit(d)
    def test_boundary_claim(self):self.assertIn("no current grade",audit(self.d)["claim"])
