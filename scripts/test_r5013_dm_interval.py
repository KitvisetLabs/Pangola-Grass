import json,unittest
from fractions import Fraction as F
from r5013_dm_interval import robust,DATA
class IntervalTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def case(self,f,h):return robust(self.d,as_is=True,fresh_range=f,hay_range=h)
    def test_straddle(self):
        a=self.case(["1","1"],[".7",".8"]);self.assertEqual(a["winner"],"not-robust");self.assertLess(F(a["hay_minus_fresh"][0]),0);self.assertGreater(F(a["hay_minus_fresh"][1]),0)
    def test_robust_hay(self):self.assertEqual(self.case([".9","1"],[".8","1"])["winner"],"hay")
    def test_robust_fresh(self):self.assertEqual(self.case(["1","1"],[".6",".7"])["winner"],"fresh")
    def test_boundary(self):self.assertEqual(self.case(["0","1"],[".8","1"])["state"],"unbounded-or-zero-output")
    def test_unknown(self):self.assertEqual(self.case(None,[".8","1"])["state"],"unresolved")
    def test_invalid(self):
        with self.assertRaises(ValueError):self.case([".9",".8"],[".7",".8"])
if __name__=="__main__":unittest.main()
