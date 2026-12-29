import unittest,json
from dld2014_methane_scope import audit,DATA
class DLD2014ScopeTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_daily(self):self.assertEqual(self.r["daily_relative_pct"],49.35)
    def test_consumed(self):self.assertEqual(self.r["consumed_relative_pct"],23.08)
    def test_digestible(self):self.assertEqual(self.r["digestible_relative_pct"],8.03)
    def test_significance(self):self.assertFalse(self.r["methane_significant"])
    def test_conflict(self):self.assertEqual(self.r["table_negative"],["F2"]);self.assertTrue(self.r["abstract_conflict"]);self.assertTrue(self.r["conclusion_agrees"])
    def test_quality_not_methane(self):self.assertAlmostEqual(self.r["digestibility_difference_pp"],8.1)
if __name__=="__main__":unittest.main(verbosity=2)
