from decimal import Decimal as D,ROUND_HALF_UP
import unittest
def ratio(a,b):return (D(a)/D(b)).quantize(D(".01"),rounding=ROUND_HALF_UP)
class PangolaDairyFcrRatioTests(unittest.TestCase):
    def test_displayed_dry_intake_unadjusted_milk_means(self):
        calculated=[ratio(a,b) for a,b in [("10.54","11.86"),("12.49","12.05"),("12.09","11.15")]]
        self.assertEqual(calculated,[D(".89"),D("1.04"),D("1.08")])
        self.assertNotEqual(calculated,[D(".95"),D("1.10"),D("1.21")])
    def test_alternative_reported_corrected_milk_not_match(self):
        calculated=[ratio(a,b) for a,b in [("10.54","10.77"),("12.49","10.65"),("12.09","9.84")]]
        self.assertEqual(calculated,[D(".98"),D("1.17"),D("1.23")])
        self.assertNotEqual(calculated,[D(".95"),D("1.10"),D("1.21")])
if __name__=="__main__":unittest.main()
