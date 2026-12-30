from fractions import Fraction as F
import unittest
class Martinez1970BilingualMassScopeTests(unittest.TestCase):
    def test_display_disagreement(self):
        self.assertNotEqual(F("8.5")/F("23.2"),F("8.5")/F("32.2"))
        self.assertEqual(F(".4")*F(".117"),F(".0468"))
        self.assertEqual(F("8.5")*F(".039"),F(".3315"))
        self.assertNotEqual(F(".0468"),F(".35"))
        self.assertNotEqual(F(".3315"),F(".46"))
