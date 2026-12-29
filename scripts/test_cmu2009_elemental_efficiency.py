import unittest,json
from decimal import Decimal as D
from cmu2009_elemental_efficiency import audit,DATA,FACTORS
class ElementalTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()),json.loads(FACTORS.read_text()))
    def test_element_mass(self):self.assertTrue(all(r["r_element_total"]==D("70.7990") for r in self.a["rows"].values()))
    def test_ranked_denominators(self):
        for r in self.a["rows"].values():self.assertTrue(r["label_ratio"]>2>r["element_ratio"]>r["n_only_ratio"]>1)
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
