import unittest,json
from decimal import Decimal as D
from tikam2014_cattle_ration import audit,DATA
class RationTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_closure(self):self.assertTrue(all(r["closure"]==0 for r in self.a["rows"].values()))
    def test_supplement_mass(self):self.assertEqual(self.a["rows"]["silage"]["supplement_dm"],D(".66"))
    def test_paid_denominator(self):
        for r in self.a["rows"].values():self.assertGreater(r["whole_dmi_per_reported_adg"],r["forage_dmi_per_reported_adg"])
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
