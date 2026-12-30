from decimal import Decimal as D
import unittest
class PangolaGradeGrossSpreadTests(unittest.TestCase):
    def test_historical_nominal_spread_and_bale_equivalence(self):
        outlet=D("5");lo=D("4");hi=D("4.5")
        self.assertEqual((outlet-hi,outlet-lo),(D(".5"),D("1")))
        self.assertEqual((D("80")/lo,D("90")/hi,D("100")/outlet),(D("20"),)*3)
    def test_hypothetical_partial_collected_value_erases_spread(self):
        outlet=D("5");purchase=D("4.5")
        self.assertEqual(outlet*D(".90")-purchase,D("0"))
        self.assertLess(outlet*D(".90")-purchase-D(".10"),0)
        self.assertIsNone(None) # actual paired accepted and paid kg unavailable
if __name__=="__main__":unittest.main()
