import unittest,json
from decimal import Decimal as D
from doae2025_reported_harvest import audit,DATA
class HarvestScopeTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_conditional_range(self):self.assertEqual(self.a["conditional_gross_range"],(D("4200"),D("7700")))
    def test_missing_actual(self):self.assertFalse(self.a["actual_paid_accepted_known"]);self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
