import unittest,json
from dld_stock_capital_basis import audit,DATA
class StockCapitalTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text());self.r=audit(self.d)
    def test_capacity(self):self.assertEqual(self.r["storage_bales_per_rai"],50)
    def test_capital(self):self.assertEqual(self.r["capital_per_rai"],3500)
    def test_implied_bale(self):self.assertEqual(self.r["capital_per_storage_bale"],70)
    def test_counterexample(self):self.assertEqual(self.r["hypothetical_shortfall"],[250000,500000])
    def test_funded_quantity(self):self.assertEqual(self.r["hypothetical_max_bales"],[19444,21875])
    def test_not_actual(self):self.assertFalse(self.r["actual_financing_need_known"]);self.d["storage_bales"]=0;self.assertRaises(ValueError,audit,self.d)
if __name__=="__main__":unittest.main(verbosity=2)
