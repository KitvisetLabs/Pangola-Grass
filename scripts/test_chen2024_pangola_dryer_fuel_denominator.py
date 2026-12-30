import unittest
from fractions import Fraction as F
class Chen2024PangolaDryerFuelDenominatorTests(unittest.TestCase):
    def test_batch_ratio_range_not_weighted_cost(self):
        groups=[list(map(F,x)) for x in ((".054",".157",".017",".024",".060"),(".011",".038",".048",".016",".041"),(".055",".055",".052",".024"))]
        self.assertEqual(sum(map(len,groups)),14)
        self.assertEqual([sum(x)/len(x) for x in groups],list(map(F,(".0624",".0308",".0465"))))
        flat=sum(groups,[])
        self.assertEqual((min(flat)*1000,max(flat)*1000),(11,157))
        self.assertGreater(F(11)/F("5.28"),2)
        self.assertGreater(F(157)/F("5.28"),29)
