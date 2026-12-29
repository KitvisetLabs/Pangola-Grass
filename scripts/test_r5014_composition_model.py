import json,unittest
from r5014_composition_model import audit,DATA
class CompositionTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_abstract_conflict(self):self.assertTrue(audit(self.d)["soy_cp_source_conflict"])
    def test_hay_basis(self):self.assertAlmostEqual(audit(self.d)["hay_cp_as_is"],4.04*.8886)
    def test_extrapolation(self):self.assertTrue(audit(self.d)["model_target_outside_observed"])
    def test_rounded(self):
        a=audit(self.d)["rows"];self.assertTrue(all(x["rounding_compatible"] for x in a.values()));self.assertAlmostEqual(a["DE"]["display_equation_at_100"],2.272)
    def test_no_quality(self):self.assertFalse(audit(self.d)["actual_quality_or_feed_use_verified"])
if __name__=="__main__":unittest.main()
