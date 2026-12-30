from fractions import Fraction as F
import unittest
class Dld2005R4824SatisfactionOutcomeTests(unittest.TestCase):
    def test_item_means_not_gross(self):
        a=list(map(F,"6.23 5.82 6.01 6.17 6.24 6.72 6.07 6.21 6.23 6.64 8.22 8.21 8.43 7.57 7.77 7.70 7.69 5.75 5.91 7.43".split()))
        self.assertEqual(sum(a),F("137.02"))
        self.assertEqual(round(sum(a)/20,2),F("6.85"))
        self.assertEqual((sum(x>8 for x in a),sum(F("6.01")<=x<=8 for x in a),sum(F("4.01")<=x<=6 for x in a)),(3,14,3))
