from fractions import Fraction as F
import unittest
class Dld2005R4824SubsidyOutputTests(unittest.TestCase):
    def test_stage_denominators(self):
        self.assertEqual(F(4347700,10),434770)
        self.assertEqual(F(4347700,200),F("21738.5"))
        self.assertEqual(F(2450,4000)*100,F("61.25"))
        self.assertEqual(F(4900000,8000000),F(2450,4000))
        self.assertEqual(F(4900000,200),24500)
        self.assertEqual(F(8000000,200),40000)
        self.assertNotEqual(40000,30000)
