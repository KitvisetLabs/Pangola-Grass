import unittest,json
from copy import deepcopy
from onfarm_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self): self.d=json.loads(DATA.read_text())
    def test_r_conflict(self): self.assertEqual(audit(self.d)["sank_r_table4_minus_table3"],18.1)
    def test_st_conflict(self): self.assertEqual(audit(self.d)["sank_st_table4_minus_table3"],-0.4)
    def test_yield_vs_ratio(self):
        r=audit(self.d); self.assertEqual(r["chaiprakarn_dm_delta_r_minus_st"],536.9); self.assertEqual((r["r_dm_per_applied_npk"],r["st_dm_per_applied_n"]),(34.6,73.2))
    def test_replicates(self): self.assertTrue(audit(self.d)["source_replication_scope_conflict"])
    def test_farmer_rate(self):
        d=deepcopy(self.d);d["farmer_rate_actual_consistency"]=True
        with self.assertRaises(ValueError):audit(d)
    def test_zero_denominator(self):
        d=deepcopy(self.d);d["table4_st_n_kg_rai"]=0
        with self.assertRaises(ValueError):audit(d)
