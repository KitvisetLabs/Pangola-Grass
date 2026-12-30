from fractions import Fraction as F
import unittest
def possible(values):
    found=[]
    for n in range(1,121):
        counts=[[i for i in range(n+1) if round(F(i,n)*100,1)==F(v)] for v in values]
        if all(len(c)==1 for c in counts) and sum(c[0] for c in counts)==n:found.append(n)
    return found
class Dld2005R4824BeforeAfterDenominatorTests(unittest.TestCase):
    def test_conditional_denominators(self):
        before=possible(("50","39.8","10.2"));after=possible(("48.1","39.8","12"))
        self.assertEqual(before,[88,98,108,118])
        self.assertEqual(after,[108])
        self.assertEqual(set(before)&set(after),{108})
        self.assertEqual(F("68326.85")-F("65691.67"),F("2635.18"))
