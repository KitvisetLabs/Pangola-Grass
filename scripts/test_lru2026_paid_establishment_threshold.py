import unittest
from decimal import Decimal as D
from lru2026_paid_establishment_threshold import conditional_input_headroom,accepted_mass
class LoeiPaidThresholdTests(unittest.TestCase):
    def test_conditional_input_value_ratio(self):
        self.assertEqual(conditional_input_headroom(1940,1620,300,100,1,1),D("1.6"))
        self.assertEqual(conditional_input_headroom(1940,1620,300,100,.5,1),D(".8"))
    def test_quality_acceptance_can_reverse(self):
        self.assertLess(accepted_mass(1940,.8),accepted_mass(1620,1))
    def test_missing_actual_evidence(self):
        self.assertIsNone(conditional_input_headroom(1940,1620,300,100,None,1))
        self.assertIsNone(conditional_input_headroom(1940,1620,300,100,1,None))
if __name__=="__main__":unittest.main()
