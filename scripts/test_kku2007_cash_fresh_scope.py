import unittest,json
from decimal import Decimal as D
from kku2007_cash_fresh_scope import audit,DATA
class CashTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_product(self):self.assertEqual(D(audit(self.d)["conditional_product_of_means"]),D("20239.8132"))
    def test_receipt_range(self):
        a=audit(self.d);self.assertGreater(D(a["conditional_all_fresh_sale_range"][0]),D(self.d["cash_receipts_year"]))
    def test_fraction_range(self):
        lo,hi=map(D,audit(self.d)["conditional_cash_over_all_fresh_range"]);self.assertTrue(0<lo<hi<1)
    def test_unknown(self):
        a=audit(self.d);self.assertFalse(a["actual_marketed_fraction_known"]);self.assertFalse(a["actual_current_price_known"])
if __name__=="__main__":unittest.main()
