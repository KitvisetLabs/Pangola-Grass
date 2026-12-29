import json,unittest
from dld2017_silage_cost import audit,container_condition,DATA
class CostTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_printed_total(self):self.assertAlmostEqual(audit(self.d)["display_silage_reconstructed"],1.25)
    def test_exact_fresh(self):self.assertAlmostEqual(audit(self.d)["fresh_unit_exact"],11980/26700)
    def test_footnote(self):
        a=audit(self.d);self.assertAlmostEqual(a["chop_exact"],.105);self.assertAlmostEqual(a["container_exact"],.2);self.assertAlmostEqual(a["mixed_precision_unit"],11980/26700+.805)
    def test_less_utilization(self):self.assertAlmostEqual(container_condition(self.d,uses=2,kg=75),.4)
    def test_missing_basis(self):
        for u,k in ((0,75),(True,75),(4,0),(4,76)):
            with self.assertRaises(ValueError):container_condition(self.d,uses=u,kg=k)
    def test_no_sale_or_full_cost(self):
        a=audit(self.d);self.assertFalse(a["actual_saleable_unit_known"]);self.assertFalse(a["full_cost_known"])
if __name__=="__main__":unittest.main()
