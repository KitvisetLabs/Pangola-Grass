from fractions import Fraction as F
import unittest
class Sanchez2008MushroomIndexTests(unittest.TestCase):
    def test_source_relative_only(self):
        a,b,c=map(F,("11.0","26.4","48.1"))
        self.assertEqual(b/a,F(12,5))
        self.assertEqual(c/b,F(481,264))
        observed={"actual_accepted_mass":None,"actual_paid_cost":None,"BE_denominator":None}
        self.assertTrue(all(x is None for x in observed.values()))
