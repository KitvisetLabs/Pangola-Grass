from fractions import Fraction as F
import unittest
class Dld2005R4824IncomeDistributionTests(unittest.TestCase):
    def test_conditional_integer_counts(self):
        values=("19.2","52.5","12.5","5.0",".8","10.0")
        counts=[[n for n in range(121) if round(F(n,120)*100,1)==F(v)] for v in values]
        self.assertEqual(counts,[[23],[63],[15],[6],[1],[12]])
        self.assertEqual(sum(c[0] for c in counts),120)
        self.assertEqual(round(F("16464.43")*120/97,3),F("20368.367"))
        self.assertEqual(round(F(86,120)*100,1),F("71.7"))
