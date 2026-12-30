import unittest
from fractions import Fraction as F
from test_dld2005_r4824_before_after_denominator import possible
class Dld2005R4824AreaDenominatorTests(unittest.TestCase):
    def test_area_compatibility_not_actual_response(self):
        self.assertEqual(possible(("40.2","35.7","24.1")),[112])
        self.assertEqual([round(F(k,112)*100,1) for k in (45,40,27)],[F("40.2"),F("35.7"),F("24.1")])
        self.assertGreater(120*F("8.56"),1000)
        self.assertLess(112*F("8.56"),1000)
        self.assertEqual(112*F("8.56"),F("958.72"))
