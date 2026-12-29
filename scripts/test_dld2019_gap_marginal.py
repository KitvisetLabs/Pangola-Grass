import json,unittest
from dld2019_gap_marginal import audit,count,overlap,DATA
class GapTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_attitude_bounds(self):
        a=audit(self.d);self.assertEqual(a["income_customers_joint_bounds"],[115,146]);self.assertEqual(a["price_more_cost_joint_bounds"],[92,128])
    def test_practice_header_counterexample(self):
        a=audit(self.d);self.assertEqual(a["soil_water_counts"],[56,85,39]);self.assertAlmostEqual(a["soil_water_score_2_1_0"],1.094444444);self.assertAlmostEqual(a["soil_water_score_2_1_3"],1.744444444)
    def test_water_overlap_not_exclusive(self):self.assertEqual(audit(self.d)["irrigation_rainwater_joint_bounds"],[53,107])
    def test_round(self):
        self.assertEqual(count(82.78,180),149)
        with self.assertRaises(ValueError):count(82.5,180)
    def test_missing_joint(self):
        self.assertFalse(audit(self.d)["observed_joint_or_market_price_known"])
        with self.assertRaises(ValueError):overlap(181,2,180)
if __name__=="__main__":unittest.main()
