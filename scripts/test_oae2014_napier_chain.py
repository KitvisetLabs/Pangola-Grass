import unittest,json
from decimal import Decimal as D
from oae2014_napier_chain import audit,DATA
class NapierChainTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_margin(self):self.assertEqual((self.a["rows"]["self"]["printed_minus_computed"],self.a["rows"]["sale"]["printed_minus_computed"]),(D("0"),D("-.10")))
    def test_marketing_plus_return(self):self.assertEqual(self.a["rows"]["sale"]["marketing_plus_return"],D("1.10"))
    def test_routes(self):self.assertEqual(self.a["route_sum"],D("21.74"));self.assertTrue(self.a["route_equals_sale_share"]);self.assertEqual(self.a["use_sale_sum"],100)
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
