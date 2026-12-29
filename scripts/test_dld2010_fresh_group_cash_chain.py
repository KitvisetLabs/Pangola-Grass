import unittest
from decimal import Decimal as D
from dld2010_fresh_group_cash_chain import available_cash,realized_from_matched_lot
class CashChainTests(unittest.TestCase):
    def test_nonpayment_hypothetical(self):
        self.assertEqual(available_cash(20,0,35,15,0),D(-30))
        self.assertEqual(available_cash(20,40,35,15,0),D(10))
    def test_missing_or_unmatched_not_zero(self):
        self.assertIsNone(available_cash(20,None,35,15,0))
        self.assertIsNone(realized_from_matched_lot(100,40,False))
        self.assertIsNone(realized_from_matched_lot(None,40,True))
    def test_acceptance_not_cash_until_settlement(self):
        self.assertIsNone(realized_from_matched_lot(100,None,True))
        self.assertEqual(realized_from_matched_lot(100,0,True),D(0))
        self.assertEqual(realized_from_matched_lot(100,40,True),D(40))
if __name__=="__main__":unittest.main()
