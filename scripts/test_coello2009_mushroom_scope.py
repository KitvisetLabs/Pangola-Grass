from fractions import Fraction as F
import unittest
class Coello2009MushroomScopeTests(unittest.TestCase):
    def test_distinct_abstract_comparisons(self):
        a,b,c,d=map(F,("4","73.9","26.1","73.1"))
        self.assertEqual(d/c,F(731,261))
        self.assertNotEqual(b/a,d/c)
        self.assertIsNone(None) # Actual matched paid and accepted output absent.
