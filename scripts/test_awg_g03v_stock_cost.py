import json,unittest
from awg_g03v_stock_cost import cost_scope,DATA
class StockCostTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def case(self,k,f):return cost_scope(self.d,end=self.d[k],accepted_fraction=f)
    def test_full(self):
        a,b=self.case("end_early","1"),self.case("end_late","1");self.assertEqual((a["paid_per_served"],b["paid_per_served"]),("4","4"));self.assertEqual((a["conditional_resource_cost"],b["conditional_resource_cost"]),("2","8/3"))
    def test_zero(self):
        self.assertEqual(self.case("end_early","0")["conditional_resource_cost"],"4");self.assertEqual(self.case("end_late","0")["conditional_resource_cost"],"4")
    def test_half(self):
        self.assertEqual(self.case("end_early","1/2")["conditional_resource_cost"],"8/3");self.assertEqual(self.case("end_late","1/2")["conditional_resource_cost"],"16/5")
    def test_unknown(self):
        a=self.case("end_early",None);self.assertEqual(a["state"],"stock-quality-unknown");self.assertIsNone(a["conditional_resource_cost"])
    def test_invalid(self):
        with self.assertRaises(ValueError):self.case("end_early","1.1")
    def test_no_sale(self):self.assertFalse(self.case("end_early","1")["actual_sale_cost_known"])
if __name__=="__main__":unittest.main()
