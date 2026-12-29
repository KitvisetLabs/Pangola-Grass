import unittest,json
from ku_machine_cost_basis import audit,DATA
class MachineBasisTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_dm(self):self.assertEqual(self.r["dry_mass_kg"],15.6)
    def test_cost_basis(self):self.assertEqual(self.r["range_per_nominal_dm_kg"],[.3372,.7577])
    def test_ratio(self):self.assertEqual(self.r["high_low_ratio"],2.2471)
    def test_missing(self):self.assertEqual(self.r["incomplete_case_count"],1)
    def test_partial(self):self.assertTrue(self.r["mower_only_not_complete"])
    def test_full(self):self.assertFalse(self.r["full_cost_known"])
if __name__=="__main__":unittest.main(verbosity=2)
