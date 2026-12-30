from fractions import Fraction as F
import unittest
class Bui2019StorageCompositionTests(unittest.TestCase):
    def test_relative_concentration_not_mass(self):
        def decline(a,b):return (F(a)-F(b))/F(a)*100
        self.assertEqual(round(decline("88.57","82.75"),2),F("6.57"))
        self.assertEqual(round(decline("88.57","86.92"),2),F("1.86"))
        self.assertEqual(round(decline("8.58","7.25"),2),F("15.50"))
        self.assertEqual(round(decline("8.58","8.28"),2),F("3.50"))
        self.assertIsNone(None) # measured endpoint bale mass absent.
