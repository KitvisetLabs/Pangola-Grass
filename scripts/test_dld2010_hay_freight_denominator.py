import unittest
from decimal import Decimal as D
from dld2010_hay_freight_denominator import conditional_freight,actual_delivery_per_accepted_kg
class FreightDenominatorTests(unittest.TestCase):
    def test_two_conditional_denominators(self):
        self.assertEqual(conditional_freight(5,.2,"warehouse"),D(1))
        self.assertEqual(conditional_freight(5,.2,"delivered"),D("1.25"))
    def test_undetermined_basis(self):
        self.assertIsNone(conditional_freight(5,.2,"unknown"))
        self.assertIsNone(actual_delivery_per_accepted_kg(None,100))
        self.assertIsNone(actual_delivery_per_accepted_kg(100,None))
    def test_no_invalid_fraction(self):
        with self.assertRaises(ValueError):conditional_freight(5,1,"delivered")
if __name__=="__main__":unittest.main()
