import unittest
from fractions import Fraction as F
class Isuwan2016PangolaReplicationScope(unittest.TestCase):
    def test_units_distinct_from_repeated_measurements(self):
        self.assertEqual(5*4,20)
        self.assertEqual(5*4*5,100)
        self.assertEqual(4*5*2,40)
        self.assertEqual(F(5*4*5,5*4),5)
    def test_pseudoreplication_not_additional_independent_units(self):
        # Conditional perfect within-unit correlation; not empirical variance estimate.
        distinct=4;duplicate=2
        self.assertEqual(distinct*duplicate,8)
        self.assertEqual(distinct,4)
if __name__=="__main__":unittest.main()
