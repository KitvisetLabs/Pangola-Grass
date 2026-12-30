from decimal import Decimal as D
import unittest
class RuziAskingNoSalesTests(unittest.TestCase):
    def test_historical_asking_margin_not_cash_received(self):
        bags=150;cost=D("29.37");asking=D("45")
        self.assertEqual(asking-cost,D("15.63"))
        self.assertEqual(bags*(asking-cost),D("2344.50"))
        actual_sold=0
        self.assertEqual(actual_sold*asking,D("0"))
        self.assertNotEqual(actual_sold*asking,bags*asking)
    def test_cash_and_noncash_assessed_categories(self):
        cash=D("1.71")+D("9.00")
        noncash=D("15.00")+D("0.53")+D("3.13")
        self.assertEqual(cash,D("10.71"))
        self.assertEqual(noncash,D("18.66"))
        self.assertEqual(cash+noncash,D("29.37"))
        self.assertNotEqual(D("45")-cash,D("45")-cash-noncash)
if __name__=="__main__":unittest.main()
