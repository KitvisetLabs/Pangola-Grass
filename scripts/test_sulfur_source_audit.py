import unittest,json
from copy import deepcopy
from sulfur_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_n_balance(self):self.assertEqual(audit(self.d)["apparent_n_kg_rai"],[21.022,20.022,21.0])
    def test_delta(self):self.assertEqual(audit(self.d)["nominal_n_delta"],[0.022,-0.978,0.0])
    def test_dm_6week(self):self.assertFalse(audit(self.d)["dm_6week_linear_significance"])
    def test_cp_6week(self):self.assertTrue(audit(self.d)["cp_6week_linear_significance"])
    def test_early(self):self.assertTrue(audit(self.d)["dm_2week_linear_significance"])
    def test_invalid(self):
        d=deepcopy(self.d);d["urea_kg_rai"][1]=-1
        with self.assertRaises(ValueError):audit(d)
