import unittest,json
from decimal import Decimal as D
from cmu2009_oxide_element import audit,DATA
class OxideTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_first_conversion(self):self.assertEqual((self.a["rows"]["first"]["converted_p"],self.a["rows"]["first"]["converted_k"]),(D("3.27300"),D("6.22650")))
    def test_first_nonmatch(self):self.assertFalse(self.a["rows"]["first"]["printed_p_agrees"]);self.assertFalse(self.a["rows"]["first"]["printed_k_agrees"])
    def test_later_rounding(self):self.assertTrue(self.a["rows"]["later"]["printed_p_agrees"]);self.assertTrue(self.a["rows"]["later"]["printed_k_agrees"])
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
