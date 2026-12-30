import unittest
from fractions import Fraction as F
class Taiwan2023PangolaValuationGapTests(unittest.TestCase):
    def test_gap_closed_and_yearly_nominal_arithmetic(self):
        q0,p0,v0=202608,1050,212738
        q1,p1,v1=200166,1080,216179
        q2,p2,v2=201544,1080,217667
        self.assertEqual(F(q1*p1,1000)-v1,F("0.28"))
        self.assertEqual(q1-q0,-2442)
        self.assertEqual(v1-v0,3441)
        self.assertEqual(p2,p1)
        self.assertEqual(q2-q1,1378)
        self.assertEqual(v2-v1,1488)
        self.assertEqual(F((q2-q1)*p1,1000),F("1488.24"))
        self.assertEqual(216179+421108+997678,1634965)
