from fractions import Fraction as F
import unittest
class Dld2005R4824AreaCohortTests(unittest.TestCase):
    def test_conditional_area_inconsistency(self):
        self.assertEqual(F(1000,200),5)
        self.assertEqual(F("8.56")*120,F("1027.2"))
        self.assertGreater((F("8.56")-F(".005"))*120,1000)
