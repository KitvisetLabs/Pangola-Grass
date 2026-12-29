import unittest,json
from copy import deepcopy
from nirs_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_mean(self):self.assertEqual(audit(self.d)["adf_eq3_lab_minus_nirs"],19.99)
    def test_bias(self):self.assertTrue(audit(self.d)["adf_eq3_bias_conflict"])
    def test_criterion(self):
        a=audit(self.d);self.assertEqual(a["adf_eq6_sepc_sec"],1.3574);self.assertFalse(a["adf_eq6_passes_document_criterion"])
    def test_ndf(self):self.assertTrue(audit(self.d)["ndf_eq6_not_minimum_selected_comparison"])
    def test_adl(self):self.assertTrue(audit(self.d)["adl_treatment_index_conflict"])
    def test_denominator(self):
        d=deepcopy(self.d);d["adf_eq6_sec"]=0
        with self.assertRaises(ValueError):audit(d)
