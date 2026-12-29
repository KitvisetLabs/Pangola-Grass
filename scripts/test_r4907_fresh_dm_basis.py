import unittest,json
from r4907_fresh_dm_basis import audit,DATA
class FreshBasisTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_means(self):
        a=audit(self.d)["rows"];self.assertEqual(a["150"]["simple_fresh_mean"],12931.5);self.assertEqual(a["500"]["simple_fresh_mean"],14479)
    def test_discrepancies(self):
        a=audit(self.d)["rows"];self.assertEqual(a["150"]["reported_minus_simple"],-58.5);self.assertEqual(a["500"]["reported_minus_simple"],72)
    def test_ratio_denominator(self):
        for a in audit(self.d)["rows"].values():self.assertNotEqual(a["two_year_dm_fraction_pct"],a["ratio_using_printed_fresh_mean_pct"])
    def test_not_correction(self):
        a=audit(self.d);self.assertFalse(a["raw_weighting_known"]);self.assertFalse(a["actual_local_quality_known"])
if __name__=="__main__":unittest.main()
