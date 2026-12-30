import unittest
from decimal import Decimal as D
from dld2006_calf_cost_component_scope import sum_components,implied_unit,residual
class CalfCostComponentTests(unittest.TestCase):
    def test_whole_cost_closes(self):
        self.assertEqual(sum_components([1296,1266.75,516.09]),D("3078.84"))
        self.assertEqual(implied_unit(516.09,172.03),D(3))
    def test_first_stage_residual(self):
        self.assertEqual(residual(1529.51,[1290,216.75,16.76]),D(6))
        self.assertEqual(residual(1529.51,[1296,216.75,16.76]),D(0))
    def test_text_concentrate_difference(self):
        self.assertEqual(D("1266.95")-D("1266.75"),D(".20"))
        self.assertIsNone(implied_unit(516.09,None))
if __name__=="__main__":unittest.main()
