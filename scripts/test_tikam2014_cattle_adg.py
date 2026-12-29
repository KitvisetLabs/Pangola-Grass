import unittest,json
from decimal import Decimal as D
from tikam2014_cattle_adg import audit,DATA
class ADGTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_ruzi_nonoverlap(self):self.assertFalse(self.a["rows"]["ruzi"]["overlap"])
    def test_other_overlap(self):self.assertTrue(all(self.a["rows"][k]["overlap"] for k in ("fresh","hay","silage")))
    def test_ruzi_gain_per_90(self):self.assertEqual(self.a["rows"]["ruzi"]["gain_per_90"],D("27.8")/90)
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
