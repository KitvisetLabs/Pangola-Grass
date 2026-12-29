import unittest
from decimal import Decimal as D
from dld2010_machine_service_fee import spread,fee_multiple,simple_payback
class MachineFeeScopeTests(unittest.TestCase):
    def test_reported_cost_vs_proposed_fee(self):
        self.assertEqual(spread(17,8.57),D("8.43"))
        self.assertEqual(spread(18,8.57),D("9.43"))
    def test_revenue_double_not_net_double(self):
        self.assertLess(fee_multiple(17,8.57),D(2))
        self.assertGreater(fee_multiple(18,8.57),D(2))
        self.assertLess(spread(18,8.57),D("17.14"))
    def test_missing_payback(self):
        self.assertIsNone(simple_payback(None,100))
        self.assertIsNone(simple_payback(100,None))
if __name__=="__main__":unittest.main()
