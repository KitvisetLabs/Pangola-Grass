from decimal import Decimal as D,ROUND_HALF_UP
import unittest
def percent(x,y):return (D(x)/D(y)*100).quantize(D(".01"),rounding=ROUND_HALF_UP)
class PangolaDairyIntakeRatioTests(unittest.TestCase):
    def test_roughage_ratio_of_displayed_means_differs_printed(self):
        actual=[percent(a,b) for a,b in [("3.95","6.03"),("6.92","7.05"),("6.17","6.69")]]
        self.assertEqual(actual,[D("65.51"),D("98.16"),D("92.23")])
        self.assertNotEqual(actual,[D("65.32"),D("98.09"),D("92.32")])
    def test_total_ratio_of_means_not_reported_percentage(self):
        actual=[percent(a,b) for a,b in [("10.54","12.63"),("12.49","13.29"),("12.09","12.62")]]
        self.assertEqual(actual,[D("83.45"),D("93.98"),D("95.80")])
        self.assertNotEqual(actual,[D("83.82"),D("93.22"),D("96.31")])
if __name__=="__main__":unittest.main()
