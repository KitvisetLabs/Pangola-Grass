from decimal import Decimal as D,ROUND_HALF_UP
import unittest
class PangolaDairyCostComponentTests(unittest.TestCase):
    def test_displayed_mean_component_difference_and_rounding(self):
        rough=(D("31.83")+D("20.81"))/2-D("10.4")
        concentrate=D("65.36")-(D("51.45")+D("54.76"))/2
        total=(D("83.28")+D("75.57"))/2-D("75.76")
        self.assertEqual(rough,D("15.92"));self.assertEqual(concentrate,D("12.255"))
        self.assertEqual(total,D("3.665"))
        self.assertEqual(total.quantize(D(".01"),rounding=ROUND_HALF_UP),D("3.67"))
        self.assertEqual(D("15.92")-D("12.26"),D("3.66"))
    def test_displayed_components_not_all_exact_total(self):
        self.assertEqual(D("9.09")+D("60.89"),D("69.98"))
        self.assertEqual(D("69.99")-D("69.98"),D(".01"))
        self.assertEqual(D("31.83")+D("51.45"),D("83.28"))
        self.assertEqual(D("20.81")+D("54.76"),D("75.57"))
if __name__=="__main__":unittest.main()
