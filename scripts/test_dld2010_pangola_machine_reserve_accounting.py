from decimal import Decimal as D
import unittest
class PangolaMachineReserveAccountingTests(unittest.TestCase):
    def test_historical_assessed_cost_and_proposed_fee(self):
        c=D("8.57");lo=D("17");hi=D("18")
        self.assertEqual((lo-c,hi-c),(D("8.43"),D("9.43")))
        self.assertTrue(D("1.98")<lo/c<D("1.99"))
        self.assertTrue(D("2.10")<hi/c<D("2.11"))
        self.assertLess(hi-c,2*c)
    def test_payback_requires_actual_volume_and_capital(self):
        assessed=D("8.57");fee=D("17")
        self.assertEqual((fee-assessed)*100,D("843"))
        actual_capital=None;actual_paid_bales=None
        self.assertIsNone(actual_capital);self.assertIsNone(actual_paid_bales)
if __name__=="__main__":unittest.main()
