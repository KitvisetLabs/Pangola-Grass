import unittest,json
from pg_r14_cpy_acceptance_interval import audit,DATA
class IntervalTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_straddle(self):self.assertEqual(audit(self.d,(100,100),(".8","1"),(".9","1"))["ranking"],"unresolved")
    def test_robust_30(self):self.assertEqual(audit(self.d,(100,120),("1","1"),("1","1"))["ranking"],"30")
    def test_robust_45(self):self.assertEqual(audit(self.d,(0,10),("1","1"),("1","1"))["ranking"],"45")
    def test_cost_uncertainty(self):self.assertEqual(audit(self.d,(0,100),("1","1"),("1","1"))["ranking"],"unresolved")
    def test_unknown(self):self.assertIsNone(audit(self.d,(100,100),None,(".9","1"))["ranking"])
    def test_zero(self):
        with self.assertRaises(ValueError):audit(self.d,(100,100),(0,1),(1,1))
if __name__=="__main__":unittest.main()
