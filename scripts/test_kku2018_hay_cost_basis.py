import json,unittest
from kku2018_hay_cost_basis import audit,DATA
class KkuTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_g1(self):
        a=audit(self.d)["cases"]["g1"];self.assertAlmostEqual(a["footnote_reconstructed"],53.777);self.assertAlmostEqual(a["table_reconstructed"],56.112)
    def test_all_closer_footnote(self):
        self.assertTrue(all(x["footnote_abs_delta"]<.05 and x["table_abs_delta"]>2 for x in audit(self.d)["cases"].values()))
    def test_ratio_not_equal(self):
        a=audit(self.d)["cases"]["g1"];self.assertNotEqual(round(a["ratio_of_daily_mean"],2),a["reported_ratio"])
    def test_scope(self):
        a=audit(self.d);self.assertFalse(a["actual_price_known"]);self.assertFalse(a["unit_basis_resolved"])
    def test_invalid(self):
        self.d["cases"][0]["gain"]=0
        with self.assertRaises(ValueError):audit(self.d)
if __name__=="__main__":unittest.main()
