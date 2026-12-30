import unittest
from fractions import Fraction as F
from test_dld2005_r4824_before_after_denominator import possible
class Dld2005R4824YieldClassTests(unittest.TestCase):
    def test_reported_bins_and_conditional_top_bin(self):
        self.assertEqual(possible(("19.2","45.8","3.3","8.3","13.3","10")),[120])
        counts=(23,55,4,10,16,12)
        self.assertEqual(sum(counts),120)
        self.assertEqual([round(F(x,120)*100,1) for x in counts],[F(x) for x in ("19.2","45.8","3.3","8.3","13.3","10")])
        total=120*F("10132.73")
        high_lower=total-(55*5000+4*10000+10*15000+16*20000)
        self.assertEqual(high_lower,F("430927.6"))
        self.assertGreater(high_lower/12,35000)
