import unittest
from pg_r15_cpy_normalization import audit
class NormalizationTests(unittest.TestCase):
    def test_exact_invariance(self):
        for f in (0,1,25,100,1000):self.assertTrue(audit(f)["exact_invariant"])
    def test_mixed_reverses(self):
        a=audit(0);self.assertEqual(a["total_rank"],"45");self.assertEqual(a["normalized_rank"],"45");self.assertEqual(a["mixed_rank"],"30")
    def test_fixed_changes_real_conditional_rank(self):self.assertEqual(audit(100)["total_rank"],"30")
    def test_no_actual(self):self.assertFalse(audit(0)["actual_price_known"])
if __name__=="__main__":unittest.main()
