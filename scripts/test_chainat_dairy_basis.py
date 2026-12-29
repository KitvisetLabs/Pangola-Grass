import unittest,json
from chainat_dairy_basis import audit,DATA
class DairyBasisTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_g1(self):self.assertAlmostEqual(self.r["groups"]["G1"]["ratio_of_means"],5.9013)
    def test_g2(self):self.assertAlmostEqual(self.r["groups"]["G2"]["ratio_of_means"],6.9112)
    def test_g3(self):self.assertAlmostEqual(self.r["groups"]["G3"]["ratio_of_means"],6.7776)
    def test_order_differs(self):self.assertNotEqual(self.r["ratio_order"],self.r["reported_order"])
    def test_income_closes(self):self.assertTrue(all(g["implied_milk_value"]==14 for g in self.r["groups"].values()))
    def test_no_significant_ranking(self):self.assertFalse(self.r["unit_cost_significant"])
if __name__=="__main__":unittest.main(verbosity=2)
