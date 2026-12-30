from fractions import Fraction as F
import unittest
class Dld2005SeedPaymentTimingTests(unittest.TestCase):
    def test_conditional_counts(self):
        for value,expected in zip(("33.7","24.6","2.7","1.6",".5"),(63,46,5,3,1)):
            self.assertEqual([n for n in range(188) if round(F(n,187)*100,1)==F(value)],[expected])
        self.assertEqual(F("33.7")-F(".5"),F("33.2"))
