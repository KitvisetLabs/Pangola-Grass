import unittest
from decimal import Decimal as D
class DLD2004CommercialAreaScopeTests(unittest.TestCase):
    def test_assessed_not_cash(self):
        for cost,gross,resid,excluding_land in [("3928.84","8068.75","4139.91","3728.84"),("4917.19","9065.36","4148.17","4717.19")]:
            cost,gross,resid,excluding_land=map(D,(cost,gross,resid,excluding_land));self.assertEqual(gross-cost,resid);self.assertEqual(cost-D(200),excluding_land)
    def test_mean_scale_not_household_mean(self):
        for area,cost,household in [("10.50","3928.84","43486.33"),("16.39","4917.19","83925.55")]:
            a,c,h=map(D,(area,cost,household));e=D(".005");self.assertGreater(h,(a+e)*(c+e)+e)
