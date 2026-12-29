import unittest
from decimal import Decimal as D
from lru2026_two_harvest_scope import two_harvest_total,gap
class LoeiHarvestScopeTests(unittest.TestCase):
    def test_separate_harvest_means(self):
        a=two_harvest_total(900,1040,"separate-harvests")
        b=two_harvest_total(760,1100,"separate-harvests")
        self.assertEqual(a,D(1940));self.assertEqual(b,D(1860));self.assertEqual(gap(a,b),D(80))
    def test_ambiguous_cumulative_cannot_sum(self):
        self.assertIsNone(two_harvest_total(900,1040,"cumulative"))
        self.assertIsNone(two_harvest_total(900,None,"separate-harvests"))
if __name__=="__main__":unittest.main()
