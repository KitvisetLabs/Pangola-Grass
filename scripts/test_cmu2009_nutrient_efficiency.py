import unittest,json
from decimal import Decimal as D
from cmu2009_nutrient_efficiency import audit,DATA
class NutrientTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_r_higher_yield(self):self.assertEqual([r["yield_difference"] for r in self.a["rows"].values()],[D("536.9"),D("542.2")])
    def test_total_label_factor(self):self.assertTrue(all(r["total_label_efficiency_factor"]>2 for r in self.a["rows"].values()))
    def test_n_only_factor(self):self.assertTrue(all(1<r["n_only_efficiency_factor"]<D("1.4") for r in self.a["rows"].values()))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
