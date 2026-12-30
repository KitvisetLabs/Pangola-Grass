import unittest
class Dld2005R4824RankedConstraintTests(unittest.TestCase):
    def test_rank_not_frequency(self):
        a=(6,5,4,3,2,1);b=(120,119,118,117,116,115)
        for counts in (a,b):
            self.assertTrue(all(x>y for x,y in zip(counts,counts[1:])))
            self.assertTrue(all(0<x<=120 for x in counts))
        self.assertNotEqual(a[0]/120,b[0]/120)
