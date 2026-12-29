import unittest
from decimal import Decimal as D
from dld2010_machine_pool_capital import aggregate_pool,autonomy_gap
class HistoricalPoolTests(unittest.TestCase):
    def test_reported_pool_closes(self):
        self.assertEqual(aggregate_pool(10,434770),D(4347700))
    def test_no_inferred_autonomy(self):
        self.assertIsNone(autonomy_gap(None,None,4347700))
        self.assertIsNone(autonomy_gap(80,20,None))
    def test_synthetic_nonfree_gap(self):
        self.assertEqual(autonomy_gap(80,20,60),D(40))
        self.assertEqual(autonomy_gap(80,20,100),D(0))
if __name__=="__main__":unittest.main()
