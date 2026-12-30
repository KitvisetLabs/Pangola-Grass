import unittest
from fractions import Fraction as F
class Taiwan2022To2023PangolaValueDecompositionTests(unittest.TestCase):
    def test_nominal_identity_not_causal_effect(self):
        q0,p0=202608,1050
        q1,p1=200166,1080
        quantity=F((q1-q0)*p0,1000)
        unit=F(q1*(p1-p0),1000)
        self.assertEqual(quantity,F("-2564.1"))
        self.assertEqual(unit,F("6004.98"))
        self.assertEqual(quantity+unit,F("3440.88"))
        self.assertEqual(216179-212738,3441)
        self.assertEqual(3441+49295+91159,1634965-1491070)
        self.assertLess(F(216179,1634965),F(212738,1491070))
