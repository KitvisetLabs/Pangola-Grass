import json,unittest
from copy import deepcopy
from cut_height_source_audit import audit, DATA
class HistoricalCutHeightTests(unittest.TestCase):
    def setUp(self): self.d=json.loads(DATA.read_text())
    def test_yield(self): self.assertEqual(audit(self.d)["dm_change_60_minus_30"],892)
    def test_protein(self): self.assertEqual(audit(self.d)["protein_change_60_minus_30"],-22)
    def test_no_monotonic_proxy(self): self.assertFalse(audit(self.d)["same_rank"])
    def test_print_mean(self):
        a=audit(self.d); self.assertEqual(a["leaf_cp_cell_mean"],7.72); self.assertTrue(a["leaf_cp_print_conflict"])
    def test_pooled_chemistry(self):
        d=deepcopy(self.d); d["chemistry_inferential"]=True
        with self.assertRaises(ValueError): audit(d)
    def test_scope(self):
        d=deepcopy(self.d); d["period_days"]=365
        with self.assertRaises(ValueError): audit(d)
