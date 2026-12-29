import unittest
from decimal import Decimal as D
from dld2010_bank_loan_lease_continuity import cash_by_source,equipment_available
class LoanLeaseScopeTests(unittest.TestCase):
    def test_loan_not_earned_cash(self):
        x=cash_by_source(20,80,0,10)
        self.assertEqual(x["available"],D(90));self.assertEqual(x["earned"],D(20));self.assertEqual(x["borrowed"],D(80))
    def test_expired_lease_no_assumed_capacity(self):
        self.assertFalse(equipment_available(False,False,False))
        self.assertTrue(equipment_available(False,False,True))
        self.assertIsNone(equipment_available(False,False,None))
    def test_unknown_finance(self):self.assertIsNone(cash_by_source(20,None,0,10))
if __name__=="__main__":unittest.main()
