import unittest,json
from decimal import Decimal as D
from tikam2014_cattle_cp import audit,DATA,RATION
class CPTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()),json.loads(RATION.read_text()))
    def test_hay_prose_conflict(self):self.assertEqual(self.a["hay_minus_fresh_cp"],D(".9"))
    def test_range_rounding(self):
        self.assertEqual(self.a["rows"]["ruzi"]["whole_cp_g_per_kg_dm"].quantize(D("1")),D("100"))
        self.assertEqual(self.a["rows"]["silage"]["whole_cp_g_per_kg_dm"].quantize(D("1")),D("114"))
    def test_supplements_nonzero(self):self.assertTrue(all(r["supplement_cp_fraction"]>0 for r in self.a["rows"].values()))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
