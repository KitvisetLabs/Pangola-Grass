import unittest
from fractions import Fraction as F
class Dld2018SakonNakhonDryYieldTests(unittest.TestCase):
    def test_annual_values_resolve_abstract_discrepancy_conditionally(self):
        rows=(("1310","1340","1300"),("860","735.41","850"),("796.67","580","542.63"))
        means=[sum(map(F,x))/3 for x in rows]
        self.assertEqual([round(x,2) for x in means],[F("1316.67"),F("815.14"),F("639.77")])
        self.assertNotEqual(round(means[1],2),F("85.14"))
        self.assertEqual(F("815.14")-F("85.14"),730)
        self.assertGreater(F("1316.66")/F("815.14"),F("1.6"))
        self.assertGreater(F("1316.66")/F("639.77"),2)
