import unittest,json
from decimal import Decimal as D
from ku2008_nong_sua_sale import audit,DATA
class SaleScopeTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_selected_cases(self):self.assertEqual(self.a["case_fraction_in_interviews"],D(".2"))
    def test_selection_not_prevalence(self):self.assertEqual(self.a["case_selection_fraction"],D(5)/D(69))
    def test_unmatched(self):self.assertFalse(self.a["historical_paid_unit_known"]);self.assertFalse(self.a["historical_price_per_kg_known"]);self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
