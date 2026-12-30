from fractions import Fraction as F
import unittest
class Dld2005R4824InvestmentDenominatorTests(unittest.TestCase):
    def test_conditional_common_denominator(self):
        values=list(map(F,".9 80.6 15.7 .9 1.9".split()))
        found=[]
        for n in range(1,121):
            counts=[[i for i in range(n+1) if round(F(i,n)*100,1)==v] for v in values]
            if all(len(c)==1 for c in counts) and sum(c[0] for c in counts)==n:
                found.append((n,[c[0] for c in counts]))
        self.assertEqual(found,[(108,[1,87,17,1,2])])
