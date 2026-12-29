import unittest,json
from awg_displacement_condition import audit,assess,DATA
class DisplacementTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text());self.r=audit(self.d)
    def test_matched(self):self.assertEqual(self.r["matched_half"]["avoided_fee_cap"],120);self.assertEqual(self.r["matched_half"]["net_saving_cap"],-30)
    def test_budget_distinct(self):self.assertEqual(self.r["matched_half"]["budget_headroom"],0)
    def test_additive(self):self.assertEqual(self.r["additive"]["avoided_fee_cap"],0);self.assertEqual(self.r["additive"]["accepted_not_displaced"],60)
    def test_missing_condition(self):self.assertIsNone(self.r["unknown"]["avoided_fee_cap"])
    def test_cap_minimum(self):
        s=self.d["scenarios"][0]|{"accepted_applied":10};self.assertEqual(assess(s,2,270)["displacement_cap"],10)
    def test_no_actual(self):self.assertFalse(self.r["matched_half"]["actual_financial_evidence"])
if __name__=="__main__":unittest.main(verbosity=2)
