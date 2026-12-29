import unittest,json
from copy import deepcopy
from swp_wtp_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_conditional_means(self):
        a=audit(self.d);self.assertEqual(a["north"]["conditional_mean_usd"],1437.78);self.assertEqual(a["northeast"]["conditional_mean_usd"],1518.11)
    def test_overall(self):self.assertEqual(audit(self.d)["overall_conditional_mean_usd"],1469.91)
    def test_yes_rates(self):
        a=audit(self.d);self.assertEqual(a["north"]["yes_pct"],75.59);self.assertEqual(a["northeast"]["yes_pct"],77.11)
    def test_share_denominator(self):
        a=audit(self.d);self.assertEqual(a["north"]["sharing_pct_all_respondents"],8.66);self.assertEqual(a["northeast"]["sharing_pct_all_respondents"],32.53)
        self.assertEqual(a["northeast"]["sharing_pct_of_yes"],42.19)
    def test_bad_sum(self):
        d=deepcopy(self.d);d["north_counts"][0]+=1
        with self.assertRaises(ValueError):audit(d)
    def test_boundary(self):self.assertIn("no actual quote",audit(self.d)["boundary"])
