import unittest,json
from machine_fee_scope import audit,DATA
class MachineFeeTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_revenue_multiple(self):self.assertEqual(self.r["revenue_twice_cost"],17.14)
    def test_surplus_multiple(self):self.assertEqual(self.r["surplus_twice_cost_revenue"],25.71)
    def test_remainder(self):self.assertEqual(self.r["listed_remainders"],[8.43,9.43])
    def test_ratio(self):self.assertEqual(self.r["listed_surplus_cost_ratio"],[.9837,1.1004])
    def test_no_payback(self):self.assertFalse(self.r["five_year_payback_verified"])
    def test_no_current_fee(self):self.assertFalse(self.r["current_fee_known"])
if __name__=="__main__":unittest.main(verbosity=2)
