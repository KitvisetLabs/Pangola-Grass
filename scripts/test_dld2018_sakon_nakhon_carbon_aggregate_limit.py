import unittest
from fractions import Fraction as F
def uniform_proxy(density,concentration):
    return F(density)*1000*F("0.3")*F(concentration)/100
class Dld2018SakonNakhonCarbonAggregateLimitTests(unittest.TestCase):
    def test_displayed_aggregate_product_does_not_reconstruct_stock(self):
        pre=uniform_proxy("3.04","1.08")
        end=uniform_proxy("2.89","1.21")
        self.assertEqual(pre,F("9.8496"))
        self.assertEqual(end,F("10.4907"))
        self.assertNotEqual(pre,F("2.85"))
        self.assertNotEqual(end,F("3.12"))
        self.assertEqual(end-pre,F("0.6411"))
        self.assertNotEqual(end-pre,F("0.27"))
