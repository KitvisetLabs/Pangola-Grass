import unittest,json
from khonkaen_fee_budget import audit,stress,DATA
class FeeBudgetTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_first(self):self.assertEqual(self.r["first"]["fee_spend"],[200,240]);self.assertEqual(self.r["first"]["headroom"],[30,70])
    def test_later(self):self.assertEqual(self.r["later"]["headroom"],[3270,3330])
    def test_ceiling(self):self.assertEqual(self.r["first"]["full_paid_unit_ceiling"],[2.25,2.7])
    def test_negative(self):self.assertLess(stress(270,100,120,3)["headroom"][0],0)
    def test_zero_volume(self):
        with self.assertRaises(ValueError):stress(270,0,120,2)
    def test_no_actual_cost(self):self.assertFalse(self.r["first"]["actual_cost_known"])
if __name__=="__main__":unittest.main(verbosity=2)
