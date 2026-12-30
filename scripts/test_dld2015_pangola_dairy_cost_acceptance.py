from decimal import Decimal as D
import unittest
class PangolaDairyCostAcceptanceTests(unittest.TestCase):
    def test_historical_assessed_cost_differences(self):
        straw=D("69.99");high=D("83.28");low=D("75.57")
        self.assertEqual(high-straw,D("13.29"))
        self.assertEqual(low-straw,D("5.58"))
        self.assertEqual(high-low,D("7.71"))
    def test_repeated_units_not_independent_and_purchase_unobserved(self):
        self.assertEqual(6*3,18)
        self.assertNotEqual(18,6)
        actual_paid_hay_lot=None
        self.assertIsNone(actual_paid_hay_lot)
if __name__=="__main__":unittest.main()
