import unittest,json
from decimal import Decimal as D
from dld2010_had_asa_items import audit,DATA
class ItemTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_had_gaps(self):self.assertEqual((self.a["rows"]["had_usual"],self.a["rows"]["had_trial"]),(D("44.70"),D("36.60")))
    def test_pg11_gaps(self):self.assertEqual((self.a["rows"]["pg11_usual"],self.a["rows"]["pg11_trial"]),(D("-.10"),D("4.00")))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
