import unittest
from decimal import Decimal as D
from dld2010_warehouse_working_capital import conditional_full_stock_gap,affordable_bales
class WarehouseCapitalTests(unittest.TestCase):
    def test_conditional_full_stock_gap(self):
        self.assertEqual(conditional_full_stock_gap(1750000,25000,70),D(0))
        self.assertEqual(conditional_full_stock_gap(1750000,25000,80),D(250000))
        self.assertEqual(conditional_full_stock_gap(1750000,25000,90),D(500000))
    def test_affordable_count_not_storage_capacity(self):
        self.assertEqual(affordable_bales(1750000,80),D(21875))
        self.assertEqual(affordable_bales(1750000,90),D(19444))
    def test_missing_actual_paid_basis(self):
        self.assertIsNone(conditional_full_stock_gap(1750000,None,80))
        self.assertIsNone(affordable_bales(None,80))
if __name__=="__main__":unittest.main()
