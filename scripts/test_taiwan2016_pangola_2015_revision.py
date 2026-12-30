import unittest
from fractions import Fraction as F
class Taiwan2016Pangola2015RevisionTests(unittest.TestCase):
    def test_same_year_revision_changes_valuation_not_quantity(self):
        old=(188808,5230,987464)
        revised=(188808,1046,197493)
        later=(188808,1046,197493)
        self.assertEqual(revised,later)
        self.assertEqual(old[0],revised[0])
        self.assertEqual(F(old[1],revised[1]),5)
        self.assertEqual(old[2]-revised[2],789971)
        self.assertEqual(1816579-1026608,789971)
        self.assertEqual(revised[2]+341455+487660,1026608)
        self.assertEqual(F(revised[0]*revised[1],1000)-revised[2],F("0.168"))
