import unittest,json
from copy import deepcopy
from nitrogen_source_iv_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self): self.d=json.loads(DATA.read_text())
    def test_day_contrasts(self): self.assertEqual(audit(self.d)["within_day_split_minus_single"],[-49,146,162])
    def test_universal_rejected(self): self.assertFalse(audit(self.d)["always_positive"])
    def test_source_difference(self): self.assertEqual(audit(self.d)["source_descriptive_delta"],[24,27,37])
    def test_nonsignificance(self):
        d=deepcopy(self.d);d["source_main_effect"][0]="significant"
        with self.assertRaises(ValueError):audit(d)
    def test_cp_no_stats(self):
        d=deepcopy(self.d);d["cp_statistical_analysis"]=True
        with self.assertRaises(ValueError):audit(d)
    def test_scope(self):
        d=deepcopy(self.d);d["days"][1]=40
        with self.assertRaises(ValueError):audit(d)
