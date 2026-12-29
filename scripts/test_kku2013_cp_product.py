import unittest,json
from decimal import Decimal as D
from kku2013_cp_product import audit,DATA
class ProductTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_45_options(self):
        a=audit(self.d);self.assertEqual(a["table_products"][45],D("613.89"));self.assertEqual(a["alternate_products"][45],D("560.04"))
    def test_rank_preserved(self):
        a=audit(self.d);self.assertEqual(a["table_highest"],35);self.assertEqual(a["alternate_highest"],35)
    def test_35_product(self):self.assertEqual(audit(self.d)["table_products"][35],D("716.9"))
    def test_acceptance_threshold(self):
        a,b=audit(self.d)["relative_acceptance_thresholds"];self.assertTrue(1<a<b)
    def test_unknown(self):
        a=audit(self.d);self.assertFalse(a["actual_cpy_measured"]);self.assertFalse(a["actual_acceptance_known"])
if __name__=="__main__":unittest.main()
