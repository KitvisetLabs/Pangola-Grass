import unittest
from decimal import Decimal as D
class R4907CelluloseEstablishmentTests(unittest.TestCase):
    def test_same_row_mean_products(self):
        for y,f,m in [("4611",".3237","1492.5807"),("4554",".3261","1485.0594"),("5275",".3483","1837.2825")]:self.assertEqual(D(y)*D(f),D(m))
        self.assertEqual(4611-4554,57);self.assertEqual(4372-4357,15)
    def test_establishment_category_not_annual(self):
        common=600+600+240+30+120;self.assertEqual(common,1590)
        self.assertEqual(tuple(common+x for x in (150,350,450)),(1740,1940,2040))
