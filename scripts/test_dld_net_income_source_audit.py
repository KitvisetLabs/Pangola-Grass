import unittest,json
from copy import deepcopy
from dld_net_income_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_a_net(self): self.assertEqual(audit(self.d)["a"]["computed_net"],[784.6,748.2])
    def test_a_discrepancies(self): self.assertEqual(audit(self.d)["a"]["printed_minus_computed"],[-0.9,137.2])
    def test_a_sign_reversal(self):
        a=audit(self.d)["a"];self.assertEqual(a["printed_change"],101.7);self.assertEqual(a["computed_change"],-36.4)
    def test_b_net(self):self.assertEqual(audit(self.d)["b"]["computed_net"],[902.0,621.5])
    def test_b_discrepancy(self):self.assertEqual(audit(self.d)["b"]["printed_minus_computed"],[0.0,33.3])
    def test_invalid(self):
        d=deepcopy(self.d);d["group_a_cost"][0]=-1
        with self.assertRaises(ValueError):audit(d)
