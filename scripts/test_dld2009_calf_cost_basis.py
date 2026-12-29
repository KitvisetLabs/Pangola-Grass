import json,unittest
from dld2009_calf_cost_basis import audit,DATA
class CalfCostTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_pangola(self):
        a=audit(self.d)["cases"]["pangola"];self.assertAlmostEqual(a["reconstructed_daily"],9.5086);self.assertAlmostEqual(a["ratio_of_means"],9.5086/.49)
    def test_other_mean_difference(self):
        a=audit(self.d)["cases"]["ruzi"];self.assertNotEqual(round(a["ratio_of_means"],2),a["reported_ratio"])
    def test_purple(self):self.assertAlmostEqual(audit(self.d)["cases"]["purple-guinea"]["reconstructed_daily"],9.1335)
    def test_no_superiority(self):
        a=audit(self.d);self.assertFalse(a["statistical_superiority_claim"]);self.assertFalse(a["actual_price_or_full_cost_known"])
    def test_invalid(self):
        self.d["cases"][0]["gain"]=0
        with self.assertRaises(ValueError):audit(self.d)
if __name__=="__main__":unittest.main()
