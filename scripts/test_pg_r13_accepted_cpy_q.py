import unittest,json
from pg_r13_accepted_cpy_q import audit,DATA
class RelativeTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_threshold(self):
        self.assertAlmostEqual(float(audit(self.d,0)["threshold"]),1.35081,places=5)
        self.assertAlmostEqual(float(audit(self.d,100)["threshold"]),.96265,places=5)
    def test_acceptance_reversal(self):
        self.assertEqual(audit(self.d,100,".95","1")["ranking"],"45")
        self.assertEqual(audit(self.d,100,"1","1")["ranking"],"30")
    def test_threshold_gt_one_feasible(self):self.assertEqual(audit(self.d,0,"1",".7")["ranking"],"30")
    def test_tie(self):
        q=audit(self.d,100)["threshold"];self.assertEqual(audit(self.d,100,q,1)["ranking"],"tie")
    def test_unknown(self):
        self.assertIsNone(audit(self.d,100)["ranking"]);self.assertFalse(audit(self.d,100)["actual_market_known"])
    def test_zero_rejected(self):
        with self.assertRaises(ValueError):audit(self.d,100,0,1)
if __name__=="__main__":unittest.main()
