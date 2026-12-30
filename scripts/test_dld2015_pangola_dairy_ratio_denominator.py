from decimal import Decimal as D,ROUND_HALF_UP
import unittest
class PangolaDairyRatioDenominatorTests(unittest.TestCase):
    def test_daily_ratio_of_means_not_printed_unit_cost(self):
        daily=[D("69.99"),D("83.28"),D("75.57")]
        milk=[D("11.86"),D("12.05"),D("11.15")]
        printed=[D("6.18"),D("7.26"),D("7.36")]
        calculated=[(a/b).quantize(D(".01"),rounding=ROUND_HALF_UP) for a,b in zip(daily,milk)]
        self.assertEqual(calculated,[D("5.90"),D("6.91"),D("6.78")])
        self.assertNotEqual(calculated,printed)
    def test_printed_partial_return_not_full_profit(self):
        price=D("14")
        self.assertEqual([price-x for x in [D("6.18"),D("7.26"),D("7.36")]],[D("7.82"),D("6.74"),D("6.64")])
        actual_full_profit=None
        self.assertIsNone(actual_full_profit)
if __name__=="__main__":unittest.main()
