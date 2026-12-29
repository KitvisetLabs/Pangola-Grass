import unittest,json
from decimal import Decimal as D
from dld_prachuap_intake_scope import audit,DATA
class IntakeTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_sample(self):self.assertEqual(audit(self.d)["animals"],20)
    def test_sum(self):
        a=audit(self.d);self.assertEqual(D(a["component_sum"]),D("9.89"));self.assertEqual(D(a["difference"]),D(".74"))
    def test_ratios(self):
        a=audit(self.d);self.assertLess(D(a["ratio_total"]),D(a["ratio_components"]));self.assertLess(D(a["ratio_components"]),D(a["reported_fcr"]))
    def test_actual(self):self.assertFalse(audit(self.d)["actual_current_market_known"])
if __name__=="__main__":unittest.main()
