import unittest
from fractions import Fraction
class DLD2003ProgramMassScopeTests(unittest.TestCase):
    def test_conditional_conversion_not_common_mass(self):
        fresh=4690428;dry_est=1172607;hay=1027714
        self.assertEqual(Fraction(dry_est,fresh),Fraction(1,4))
        self.assertEqual(fresh+hay,5718142)
        self.assertEqual(dry_est+hay,2200321)
        self.assertNotEqual(fresh+hay,dry_est+hay)
    def test_reported_value_not_cash(self):
        self.assertEqual(2751974+2129876,4881850)
