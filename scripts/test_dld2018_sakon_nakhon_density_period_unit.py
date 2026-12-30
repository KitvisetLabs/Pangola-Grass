import unittest
from fractions import Fraction as F
class Dld2018SakonNakhonDensityPeriodUnitTests(unittest.TestCase):
    def test_mean_endpoint_scope_and_units(self):
        pre=list(map(F,("3.04","3.11","3.05")))
        end=list(map(F,("2.89","2.94","3.01")))
        mean=list(map(F,("3.03","3.08","3.16")))
        self.assertEqual([a-b for a,b in zip(end,pre)],list(map(F,("-0.15","-0.17","-0.04"))))
        self.assertEqual([a-b for a,b in zip(mean,pre)],list(map(F,("-0.01","-0.03","0.11"))))
        self.assertEqual(100**3,1000000)
        self.assertGreater(F("0.089"),F("0.05"))
        self.assertLess(F("0.003"),F("0.05"))
