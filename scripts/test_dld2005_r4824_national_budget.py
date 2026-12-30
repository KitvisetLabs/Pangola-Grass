from fractions import Fraction as F
import unittest
class Dld2005R4824NationalBudgetTests(unittest.TestCase):
    def test_cross_scope_not_allocation(self):
        self.assertEqual(round(F(4347700,173350000)*100,3),F("2.508"))
        self.assertEqual(F(10,2),5)
        self.assertNotEqual(F(10,2),4)
        self.assertIsNone(None) # whole provincial cost unknown.
