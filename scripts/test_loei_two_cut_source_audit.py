import unittest,json
from copy import deepcopy
from loei_two_cut_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_sums(self):self.assertEqual(audit(self.d)["selected_two_cut_sum"],[1940,1860])
    def test_rank(self):self.assertEqual(audit(self.d)["selected_rate_300_minus_400_sum"],80)
    def test_second(self):self.assertEqual(audit(self.d)["second_cut_400_minus_300"],60)
    def test_scale(self):self.assertEqual(audit(self.d)["plot_rai_scale_first"],[900.0,760.0])
    def test_claim(self):self.assertTrue(audit(self.d)["selected_cumulative_claim_conflict"])
    def test_no_cumulative_inference(self):
        d=deepcopy(self.d);d["second_cut_stat"]="significant"
        with self.assertRaises(ValueError):audit(d)
