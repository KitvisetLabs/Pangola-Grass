import unittest,json
from decimal import Decimal as D
from tikam2017_cattle_scope import audit,DATA
class CattleScopeTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_duration(self):self.assertEqual((self.a["days"],self.a["feeding_days"]),(111,90))
    def test_group_counts(self):self.assertEqual((self.a["initial_n"],self.a["reported_n"]),(16,15))
    def test_additive_denominator(self):self.assertEqual((self.a["added_dm_kg"],self.a["incoming_mixture_kg"]),(D("3.620"),D("105")))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
