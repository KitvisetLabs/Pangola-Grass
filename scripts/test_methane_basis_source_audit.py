import unittest,json
from copy import deepcopy
from methane_basis_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_total(self):self.assertEqual(audit(self.d)["ratio_of_means_total_dmi"],[35.97,41.37])
    def test_digestible(self):self.assertEqual(audit(self.d)["ratio_of_means_digestible_dmi"],[54.89,74.39])
    def test_closeness(self):self.assertEqual(audit(self.d)["digestible_closeness"],[0.09,0.31])
    def test_daily(self):self.assertEqual(audit(self.d)["daily_descriptive_delta"],-33)
    def test_no_extra(self):self.assertIn("no carbon credit",audit(self.d)["boundary"])
    def test_zero(self):
        d=deepcopy(self.d);d["dmi_kg_day"][0]=0
        with self.assertRaises(ValueError):audit(d)
