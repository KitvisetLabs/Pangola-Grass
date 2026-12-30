from fractions import Fraction as F
import unittest
class Colmenares2017DistinctControlTests(unittest.TestCase):
    def test_distinct_comparators_and_area(self):
        controls=tuple(map(F,("51.7","68.7","44.2")))
        self.assertEqual(max(controls)/min(controls),F(687,442))
        self.assertEqual(F("26.6")-F("26.0"),F(3,5))
        self.assertNotEqual(controls[0],controls[2])
        actual_paid_accepted=None
        self.assertIsNone(actual_paid_accepted)
