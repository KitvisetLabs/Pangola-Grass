import json,unittest
from awg_g03p_cost_boundary import scenario,DATA
class CostBoundaryTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def run_case(self,inc=False):return scenario(self.d,scope="hypothetical-incoming-mass",water_included=inc)
    def test_loss_and_extra(self):
        r=self.run_case();self.assertAlmostEqual(r["base_per_saleable"],1.5625);self.assertAlmostEqual(r["combined_per_saleable"],1.5875)
    def test_no_double_count(self):self.assertAlmostEqual(self.run_case(True)["combined_per_saleable"],1.5625)
    def test_full_recovery(self):
        self.d["saleable_kg"]=100;self.assertAlmostEqual(self.run_case()["combined_per_saleable"],1.27)
    def test_unknown(self):
        self.assertEqual(scenario(self.d,scope="unknown",water_included=False)["state"],"insufficient-basis")
        self.assertEqual(scenario(self.d,scope="hypothetical-incoming-mass",water_included=None)["state"],"insufficient-basis")
    def test_invalid(self):
        for n in (0,101,float("nan"),True):
            self.d["saleable_kg"]=n
            with self.assertRaises(ValueError):self.run_case()
    def test_never_market(self):self.assertFalse(self.run_case()["actual_market_known"])
if __name__=="__main__":unittest.main()
