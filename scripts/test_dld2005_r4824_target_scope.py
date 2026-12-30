from fractions import Fraction as F
import unittest
class Dld2005R4824TargetScopeTests(unittest.TestCase):
    def test_nominal_shortfall_not_net(self):
        g,t,k=map(F,("16464.43","30000","7643.59"))
        self.assertEqual(round(g/t*100,2),F("54.88"))
        self.assertEqual(t-g,F("13535.57"))
        self.assertEqual(g-k,F("8820.84"))
        self.assertEqual(F(120,200),F(6,10))
