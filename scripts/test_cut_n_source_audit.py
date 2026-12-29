import unittest
import json
from copy import deepcopy
from cut_n_source_audit import audit, DATA
class AuditTests(unittest.TestCase):
    def setUp(self): self.d=json.loads(DATA.read_text())
    def test_label(self): self.assertTrue(audit(self.d)["n_label_conflict"])
    def test_cut(self):
        a=audit(self.d); self.assertEqual(a["per_cut_recomputed"],[342.25,518.0,700.25]); self.assertTrue(a["per_cut_45_conflict"])
    def test_oven(self): self.assertEqual(audit(self.d)["oven_leaf_mean_recomputed"],12.07)
    def test_sun(self): self.assertEqual(audit(self.d)["sun_leaf_mean_recomputed"],10.63)
    def test_no_stats(self):
        d=deepcopy(self.d); d["chemical_statistical_analysis"]=True
        with self.assertRaises(ValueError): audit(d)
    def test_bad_cut(self):
        d=deepcopy(self.d); d["cuts"][1]=0
        with self.assertRaises(ValueError): audit(d)
