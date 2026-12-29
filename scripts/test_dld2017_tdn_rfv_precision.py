import unittest,json
from dld2017_tdn_rfv_precision import audit,DATA
class PrecisionTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_tdn_all(self):self.assertTrue(all(r["tdn_overlap"] for r in audit(self.d)["rows"].values()))
    def test_rfv_one_outside(self):self.assertEqual([k for k,v in audit(self.d)["rows"].items() if not v["rfv_overlap"]],["y1-30"])
    def test_numeric(self):self.assertAlmostEqual(audit(self.d)["rows"]["y1-30"]["rfv_formula"],76.12728709)
    def test_unknown(self):
        a=audit(self.d);self.assertFalse(a["raw_sample_aggregation_known"]);self.assertFalse(a["actual_quality_known"])
if __name__=="__main__":unittest.main()
