import unittest,json
from decimal import Decimal as D
from cmu2009_period_total import audit,DATA
class PeriodTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_first_plus_three(self):self.assertEqual([r["first_plus_three"] for r in self.a["rows"].values()],[D("50.95"),D("18.75"),D("18.75")])
    def test_four_regular_matches(self):self.assertTrue(all(r["four_regular"]==r["table"] for r in self.a["rows"].values()))
    def test_conflicts(self):self.assertEqual([r["first_delta"] for r in self.a["rows"].values()],[D("-.85"),D("3.75"),D("3.75")])
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
