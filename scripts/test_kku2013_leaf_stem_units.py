import unittest,json
from kku2013_leaf_stem_units import audit,DATA
class UnitTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_impossible_percentage(self):self.assertEqual([k for k,v in audit(self.d)["rows"].items() if v["leaf_over_100"]],["45","60"])
    def test_sum(self):self.assertEqual([v["sum"] for v in audit(self.d)["rows"].values()],[38,115,147,167])
    def test_ratio(self):self.assertAlmostEqual(audit(self.d)["rows"]["45"]["ratio_reconstructed"],8.8)
    def test_unknown(self):
        a=audit(self.d);self.assertFalse(a["actual_units_known"]);self.assertFalse(a["actual_quality_known"])
if __name__=="__main__":unittest.main()
