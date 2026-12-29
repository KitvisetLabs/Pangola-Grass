import unittest,json
from dld2017_cut_age_scope import audit,DATA
class AgeTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_gap(self):self.assertAlmostEqual(audit(self.d)["prose_table_dm_gap"],5.0)
    def test_mass_ratio(self):self.assertAlmostEqual(audit(self.d)["annual_mass_ratio_pct"],28.195,places=3)
    def test_fresh_dm_ranking(self):
        a=audit(self.d);self.assertEqual(a["fresh_30_minus_45"],339.5);self.assertAlmostEqual(a["dm_45_minus_30"],1215.65)
    def test_paid_cut_denominator(self):
        a=audit(self.d);self.assertEqual(a["dm_per_cut"]["day30"],541.25);self.assertAlmostEqual(a["dm_per_cut"]["day45"],963.83125)
    def test_group_overlap(self):self.assertTrue(audit(self.d)["year2_30_60_share_group"])
    def test_no_actual(self):self.assertFalse(audit(self.d)["actual_paid_cost_known"])
if __name__=="__main__":unittest.main()
