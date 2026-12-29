import unittest,json
from r4907_early_coverage import audit,DATA
class CoverageTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_discrepancy(self):self.assertEqual(audit(self.d)["second_cut_discrepancy"],40)
    def test_mean_check(self):
        a=audit(self.d);self.assertAlmostEqual(a["table_mean"],2650.85714,places=4);self.assertAlmostEqual(a["prose_mean"],2645.14286,places=4)
    def test_early_density(self):self.assertTrue(all(x<1 for x in audit(self.d)["early_density_ratio"]))
    def test_two_years(self):self.assertEqual(audit(self.d)["annual_dm_differences"],[565,727])
    def test_no_actual(self):self.assertFalse(audit(self.d)["actual_local_acceptance_known"])
if __name__=="__main__":unittest.main()
