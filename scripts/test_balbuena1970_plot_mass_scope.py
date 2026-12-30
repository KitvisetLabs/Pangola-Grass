from fractions import Fraction as F
import unittest
class Balbuena1970PlotMassScopeTests(unittest.TestCase):
    def test_plot_mass_not_annual(self):
        a,b=F("5.6"),F("6.8")
        self.assertEqual(a/2,F("2.8"))
        self.assertEqual(b/2,F("3.4"))
        self.assertEqual((b-a)/2,F(".6"))
        self.assertEqual(b/a,F(17,14))
