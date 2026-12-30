import unittest
from decimal import Decimal as D
from bce2025_water_power_scope import conditional_specific_energy,ideal_head_bound
class BCEWaterPowerTests(unittest.TestCase):
    def test_conditional_rate_denominator(self):
        self.assertEqual(conditional_specific_energy(.55,1,True),D(".55"))
        self.assertEqual(conditional_specific_energy(.55,12,True).quantize(D(".0001")),D(".0458"))
    def test_ideal_head_limit(self):
        self.assertEqual(ideal_head_bound(550,12,True).quantize(D(".1")),D("16.8"))
    def test_missing_or_unmatched(self):
        self.assertIsNone(conditional_specific_energy(.55,12,False))
        self.assertIsNone(ideal_head_bound(550,None,True))
if __name__=="__main__":unittest.main()
