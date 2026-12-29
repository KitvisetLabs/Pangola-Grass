import unittest,json
from decimal import Decimal as D
from dld2021_commercial_area import audit,DATA
class AreaScopeTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_scope_closure(self):self.assertEqual(self.a["regional_minus_byproduct"],(22477,2042))
    def test_item_gap(self):self.assertEqual(self.a["crop_item_difference"],(12,1))
    def test_pangola_area(self):self.assertTrue(D(".29")<self.a["pangola_area_share"]<D(".30"))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
