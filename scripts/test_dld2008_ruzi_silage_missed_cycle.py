from fractions import Fraction
import unittest
class RuziMissedCycleTests(unittest.TestCase):
    def test_observed_cycles_not_planned_third(self):
        completed=2;reported=150;third=None
        self.assertEqual(Fraction(reported,completed),75)
        self.assertIsNone(third)
        self.assertNotEqual(reported,75*3)
    def test_area_denominator_and_available_stock_unknown(self):
        offered_area=5;actual_harvest_area=None;own_use=True
        self.assertIsNone(actual_harvest_area)
        self.assertTrue(own_use)
        self.assertNotEqual(actual_harvest_area,offered_area)
if __name__=="__main__":unittest.main()
