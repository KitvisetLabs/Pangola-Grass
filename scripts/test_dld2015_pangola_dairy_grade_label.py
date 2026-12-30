from decimal import Decimal as D
import unittest
class PangolaDairyGradeLabelTests(unittest.TestCase):
    def test_trial_label_not_same_as_source_reference(self):
        measured_high=D("7.91");measured_low=D("3.49")
        self.assertGreaterEqual(measured_high,D("5"))
        self.assertLess(measured_high,D("8"))
        self.assertLess(measured_low,D("5"))
        self.assertEqual(D("8")-measured_high,D(".09"))
    def test_different_reference_basis_not_market_acceptance(self):
        historical_trial_label=True;actual_buyer_accepted=None
        self.assertTrue(historical_trial_label)
        self.assertIsNone(actual_buyer_accepted)
if __name__=="__main__":unittest.main()
