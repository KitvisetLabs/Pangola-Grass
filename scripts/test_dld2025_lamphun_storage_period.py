import unittest
from decimal import Decimal as D
from dld2025_lamphun_storage_period import annual_rent,annual_unit_cost
class LamphunPeriodTests(unittest.TestCase):
    def test_two_conditional_readings(self):
        self.assertEqual(annual_rent(120000,"annual"),D(120000))
        self.assertEqual(annual_rent(120000,"monthly"),D(1440000))
    def test_unknown_period_or_quantity(self):
        self.assertIsNone(annual_rent(120000,"ambiguous_month_year"))
        self.assertIsNone(annual_unit_cost(120000,"annual",None))
        self.assertIsNone(annual_unit_cost(120000,"annual",0))
    def test_identical_synthetic_mass_does_not_settle_period(self):
        self.assertEqual(annual_unit_cost(120000,"monthly",10000),12*annual_unit_cost(120000,"annual",10000))
if __name__=="__main__":unittest.main()
