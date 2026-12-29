import unittest
from decimal import Decimal as D
from dld2010_consignment_purchase_scope import matched_cash_margin,group_owned_qty
class ConsignmentScopeTests(unittest.TestCase):
    def test_held_not_owned(self):self.assertEqual(group_owned_qty(20,80),20)
    def test_cash_and_owner_settlement_required(self):
        self.assertIsNone(matched_cash_margin("consignment",100,None,5,True))
        self.assertIsNone(matched_cash_margin("purchase",100,80,5,False))
        self.assertEqual(matched_cash_margin("consignment",100,80,5,True),D(15))
    def test_missing_not_zero(self):
        self.assertIsNone(group_owned_qty(None,80))
        self.assertIsNone(matched_cash_margin("unknown",100,80,5,True))
if __name__=="__main__":unittest.main()
