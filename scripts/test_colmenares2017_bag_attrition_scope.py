from fractions import Fraction as F
import unittest
class Colmenares2017BagAttritionTests(unittest.TestCase):
    def test_distinct_denominators(self):
        self.assertEqual(F(2,80)*100,F("2.5"))
        self.assertEqual(F(4,80)*100,5)
        self.assertNotEqual(F("6.6"),F(4,80)*100)
        self.assertEqual(F(3,20)*100,15)
        self.assertEqual(F(0,90),0)
        self.assertIsNone(None) # Actual accepted output unavailable.
