import unittest,json
from yasothon_comparator_basis import audit,DATA
class YasothonTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_net(self):self.assertTrue(all(g["net_gap"]==0 for g in self.r["groups"].values()))
    def test_ratios(self):self.assertEqual(self.r["groups"]["establishment"]["gross_cost_ratio"],2.1178);self.assertEqual(self.r["groups"]["later"]["gross_cost_ratio"],2.7137)
    def test_area(self):self.assertEqual(self.r["area_ratio"],2.5714)
    def test_household(self):self.assertEqual(self.r["groups"]["later"]["survey_hh_net_product"],2805.84)
    def test_hypothetical(self):self.assertEqual(self.r["groups"]["later"]["other_area_hypothetical_net_product"],1091.16)
    def test_scope(self):self.assertFalse(self.r["rice_net_known"]);self.assertFalse(self.r["pangola_result"])
if __name__=="__main__":unittest.main(verbosity=2)
