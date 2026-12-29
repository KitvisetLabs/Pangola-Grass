import unittest,json
from decimal import Decimal as D
from cmu2009_product_mass import audit,DATA
class ProductMassTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_compound_basis(self):self.assertEqual(self.a["product_mass"]["compound"],{"four_regular":D("100"),"establishment_plus_four":D("150"),"establishment_plus_three":D("125")})
    def test_urea_basis(self):self.assertEqual(self.a["product_mass"]["urea"],{"four_regular":D("80"),"establishment_plus_four":D("90"),"establishment_plus_three":D("70")})
    def test_other_inputs(self):self.assertEqual(self.a["st_four_regular_urea"],D("68"));self.assertEqual(self.a["stm_six_month_manure"],D("1500"))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
