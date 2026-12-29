import unittest,json
from decimal import Decimal as D
from tikam2014_cattle_as_fed import audit,DATA,RATION
class AsFedTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()),json.loads(RATION.read_text()))
    def test_fresh(self):self.assertEqual(self.a["rows"]["fresh"]["forage_as_fed"],D("2.25")/D(".2290"))
    def test_hay(self):self.assertEqual(self.a["rows"]["hay"]["forage_as_fed"],D("2.27")/D(".8358"))
    def test_whole_greater_than_forage(self):self.assertTrue(all(r["total_as_fed"]>r["forage_as_fed"] for r in self.a["rows"].values()))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
