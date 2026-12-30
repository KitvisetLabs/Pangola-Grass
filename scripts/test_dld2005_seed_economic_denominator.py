from fractions import Fraction as F
import unittest
class Dld2005SeedEconomicDenominatorTests(unittest.TestCase):
    def test_same_mean_cost_distinct_abstracts(self):
        c=F("2675.65")
        self.assertEqual(F("3974.90")-c,F("1299.25"))
        self.assertNotEqual(c/F("73.4"),c/F("72.4"))
        self.assertEqual(round(F(187,3545)*100,1),F("5.3"))
