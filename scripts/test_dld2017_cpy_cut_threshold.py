import unittest,json
from dld2017_cpy_cut_threshold import audit,DATA
class CutTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_rank_reversal(self):
        a=audit(self.d);self.assertEqual(max(a["total"],key=a["total"].get),"30");self.assertEqual(max(a["per_cut"],key=a["per_cut"].get),"60")
    def test_per_cut(self):self.assertAlmostEqual(float(audit(self.d)["per_cut"]["45"]),76.74)
    def test_threshold(self):self.assertAlmostEqual(float(audit(self.d)["threshold"]),56.43359634)
    def test_counterexample(self):
        self.assertEqual(audit(self.d,0)["conditional_30_vs_45"],"45");self.assertEqual(audit(self.d,60)["conditional_30_vs_45"],"30")
    def test_exact_tie(self):self.assertEqual(audit(self.d,audit(self.d)["threshold"])["conditional_30_vs_45"],"tie")
    def test_unknown(self):
        a=audit(self.d);self.assertIsNone(a["conditional_30_vs_45"]);self.assertFalse(a["actual_cost_known"])
if __name__=="__main__":unittest.main()
