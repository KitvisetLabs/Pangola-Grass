from fractions import Fraction as F
import unittest
class Bui2019AcceptanceCostReversalTests(unittest.TestCase):
    def test_hypothetical_acceptance_only(self):
        a=F(2475000)/(3713*F(".8835"))
        b=F(4500000)/(3772*F(".8976"))
        self.assertEqual(round(a/b,8),F(".56765663"))
        self.assertGreater(a/F(".5"),b)
        self.assertLess(a/F(".6"),b)
        self.assertLess(a/F(".5"),b/F(".5"))
        self.assertIsNone(None) # Actual accepted fraction unavailable.
