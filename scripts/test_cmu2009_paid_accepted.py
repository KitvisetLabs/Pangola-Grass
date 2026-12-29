import unittest,json
from decimal import Decimal as D
from cmu2009_paid_accepted import audit,DATA,r_lower_cost_per_accepted
class PaidAcceptedTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_limits(self):
        self.assertTrue(all(D("1.2")<x["r_to_st_paid_cost_limit_equal_acceptance"]<D("1.3") for x in self.a["rows"].values()))
    def test_counterexample(self):
        self.assertEqual(r_lower_cost_per_accepted("2827.5","2290.6","1","1","1","1"),"R")
        self.assertEqual(r_lower_cost_per_accepted("2827.5","2290.6","1","1",".7","1"),"ST")
    def test_invalid(self):
        for q in ("0","1.1","NaN"):
            with self.assertRaises(ValueError):r_lower_cost_per_accepted("2827.5","2290.6","1","1",q,"1")
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
