from fractions import Fraction
import unittest
class HistoricalIntentTests(unittest.TestCase):
    def test_reported_means_inside_different_phase_intervals(self):
        produced_lo=Fraction(2*100+3*121,5);produced_hi=Fraction(2*120+3*140,5)
        intended_lo=Fraction(100+2*151+2*201,5);intended_hi=Fraction(150+2*200+2*250,5)
        self.assertTrue(produced_lo<=121<=produced_hi)
        self.assertTrue(intended_lo<=198<=intended_hi)
        self.assertEqual(198-121,77)
        self.assertEqual(Fraction(77,121),Fraction(7,11))
    def test_intent_does_not_change_observed_inventory(self):
        observed=121;intended=198;subsequent_actual=None
        self.assertNotEqual(observed,intended)
        self.assertIsNone(subsequent_actual)
        self.assertEqual(observed,121)
if __name__=="__main__":unittest.main()
