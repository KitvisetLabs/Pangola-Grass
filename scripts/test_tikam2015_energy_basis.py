import unittest,json
from tikam2015_energy_basis import audit,DATA
class EnergyTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_rank(self):
        a=audit(self.d);self.assertEqual(a["dm_me_highest"],"silage");self.assertEqual(a["as_is_me_highest"],"hay")
    def test_numeric(self):self.assertAlmostEqual(audit(self.d)["rows"]["hay"]["as_is_me"],6.7308)
    def test_group_and_fiber(self):
        a=audit(self.d);self.assertTrue(a["fresh_silage_me_group_overlap"]);self.assertTrue(a["hay_fiber_digestibility_higher_than_silage"])
    def test_no_actual(self):self.assertFalse(audit(self.d)["actual_cost_known"])
if __name__=="__main__":unittest.main()
