from decimal import Decimal as D
import unittest
class RuziSponsoredInputTests(unittest.TestCase):
    def test_assessed_bag_cost_is_not_proven_farmer_cash(self):
        assessed=D("29.37");bags=D("9.00");fuel=D("1.71")
        self.assertEqual(bags+fuel,D("10.71"))
        self.assertEqual(bags*150,D("1350"))
        self.assertEqual(assessed-bags,D("20.37"))
        actual_farmer_paid_bag=None
        self.assertIsNone(actual_farmer_paid_bag)
    def test_borrowed_equipment_replacement_unknown_not_zero(self):
        actual_ownership=False;replacement_cost=None
        self.assertFalse(actual_ownership)
        self.assertIsNone(replacement_cost)
        self.assertNotEqual(replacement_cost,0)
if __name__=="__main__":unittest.main()
