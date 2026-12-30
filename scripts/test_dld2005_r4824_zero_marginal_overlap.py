import unittest
from test_dld2005_r4824_before_after_denominator import possible
class Dld2005R4824ZeroMarginalOverlapTests(unittest.TestCase):
    def test_same_marginal_does_not_prove_pairing(self):
        self.assertEqual(possible(("19.2","45.8","3.3","8.3","13.3","10")),[120])
        self.assertEqual(possible(("19.2","52.5","12.5","5","0.8","10")),[120])
        first=set(range(23))
        for overlap in range(24):
            second=set(range(overlap))|set(range(23,46-overlap))
            self.assertEqual(len(first),len(second))
            self.assertEqual(len(first&second),overlap)
            self.assertLessEqual(max(second),119)
