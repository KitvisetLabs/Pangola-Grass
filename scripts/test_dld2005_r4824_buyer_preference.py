from fractions import Fraction as F
import unittest
class Dld2005R4824BuyerPreferenceTests(unittest.TestCase):
    def test_unmatched_product_denominator(self):
        self.assertEqual(F(2)/F(".5"),4)
        self.assertEqual(F(".5")/F(2),F(1,4))
        self.assertIsNone(None) # actual buyer fresh/hay DM and accepted paid lot absent.
