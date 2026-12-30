import unittest
from fractions import Fraction as F
def accepted_delta(a,b):
    if a is None or b is None:return None
    if not 0<=a<=1 or not 0<=b<=1:return None
    return 140*a-60*b
class Loei2026TwoStageAcceptanceTests(unittest.TestCase):
    def test_period_reversal_and_unknown(self):
        self.assertEqual(accepted_delta(F(1),F(1)),80)
        self.assertEqual(accepted_delta(F(0),F(1)),-60)
        self.assertEqual(accepted_delta(F(3,7),F(1)),0)
        self.assertIsNone(accepted_delta(None,F(1)))
        self.assertIsNone(accepted_delta(F(2),F(1)))
