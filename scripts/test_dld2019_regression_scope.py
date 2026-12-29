import json,unittest
from dld2019_regression_scope import audit,ratio_range,DATA
class RegTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_rounding(self):self.assertTrue(all(x["rounded_compatible"] for x in audit(self.d)["selected"].values()))
    def test_disagreement(self):
        self.d["selected"][0]["t"]=10;self.assertFalse(audit(self.d)["selected"]["attitude"]["rounded_compatible"])
    def test_r_squared(self):
        self.assertTrue(audit(self.d)["r2_rounding_compatible"]);self.d["r2"]=.50;self.assertFalse(audit(self.d)["r2_rounding_compatible"])
    def test_method_unresolved(self):
        a=audit(self.d);self.assertFalse(a["method_resolved"]);self.assertFalse(a["refit_or_causal_identified"])
    def test_invalid(self):
        with self.assertRaises(ValueError):ratio_range(.55,0)
if __name__=="__main__":unittest.main()
