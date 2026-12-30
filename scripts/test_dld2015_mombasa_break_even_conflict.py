import unittest
from decimal import Decimal as D,ROUND_HALF_UP
class MombasaBreakEvenConflict(unittest.TestCase):
    def test_source_formula_conflict(self):
        cost=D("9261.10");qty=D("24435");price=D("2")
        self.assertEqual(cost/price,D("4630.55"))
        self.assertNotEqual(cost/price,D("4305.5"))
        self.assertEqual((cost/qty).quantize(D(".001"),rounding=ROUND_HALF_UP),D(".379"))
        self.assertNotEqual((cost/qty).quantize(D(".001"),rounding=ROUND_HALF_UP),D(".335"))
    def test_printed_alternates_imply_distinct_cost(self):
        self.assertEqual(D("4305.5")*D("2"),D("8611.0"))
        self.assertEqual(D(".335")*D("24435"),D("8185.725"))
        self.assertNotEqual(D("8611.0"),D("8185.725"))
if __name__=="__main__":unittest.main()
