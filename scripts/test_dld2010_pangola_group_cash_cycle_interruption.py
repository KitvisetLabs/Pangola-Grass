import unittest
class PangolaGroupCashCycleTests(unittest.TestCase):
    def test_synthetic_booked_value_not_available_cash(self):
        opening=100;member_due=80;repair=30;booked=150;received=0
        actual_cash=opening+received-member_due-repair
        naive=opening+booked-member_due-repair
        self.assertEqual(actual_cash,-10)
        self.assertEqual(naive,140)
        self.assertLess(actual_cash,0);self.assertGreater(naive,0)
    def test_historical_actual_amounts_unavailable(self):
        historical_receipt=None;historical_member_due=None;historical_repair=None
        self.assertIsNone(historical_receipt);self.assertIsNone(historical_member_due);self.assertIsNone(historical_repair)
if __name__=="__main__":unittest.main()
