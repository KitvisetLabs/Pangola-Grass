import unittest,json
from decimal import Decimal as D
from dld2010_had_asa_margin import audit,DATA
class MarginTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_had_yield(self):self.assertEqual(self.a["changes"]["had"]["yield"],D("67.20"))
    def test_had_reversal(self):self.assertEqual((self.a["changes"]["had"]["printed"],self.a["changes"]["had"]["derived"]),(D("101.70"),D("-36.40")))
    def test_pg11_negative(self):self.assertEqual((self.a["changes"]["pg11"]["printed"],self.a["changes"]["pg11"]["derived"]),(D("-247.20"),D("-280.50")))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
