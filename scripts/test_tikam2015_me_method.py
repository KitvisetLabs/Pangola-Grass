import unittest,json
from decimal import Decimal as D
from tikam2015_me_method import audit,DATA
class MethodTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_vivo(self):self.assertEqual(audit(self.d)["fresh_minus_silage"]["me_vivo"],D(".0058"))
    def test_vitro(self):self.assertEqual(audit(self.d)["fresh_minus_silage"]["me_vitro"],D("-.0150"))
    def test_reversal(self):
        a=audit(self.d)["fresh_minus_silage"];self.assertTrue(a["me_vivo"]>0>a["me_vitro"])
    def test_no_actual(self):self.assertFalse(audit(self.d)["actual_market_known"])
if __name__=="__main__":unittest.main()
