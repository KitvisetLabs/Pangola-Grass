import unittest,json
from copy import deepcopy
from season_hay_source_audit import audit,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_equal_wet_mass(self):self.assertEqual(audit(self.d,100)["illustrative_dry_mass"],[96.43,87.99,78.3])
    def test_difference(self):self.assertEqual(audit(self.d,100)["dm_cool_minus_rain_pp"],18.13)
    def test_distinct_significance(self):
        a=audit(self.d,100);self.assertTrue(a["dm_significant"]);self.assertFalse(a["cp_significant"]);self.assertFalse(a["cf_significant"]);self.assertTrue(a["p_significant"])
    def test_unit(self):self.assertTrue(audit(self.d,100)["energy_unit_unresolved"])
    def test_bad_mass(self):
        for mass in [0,-1,True]:
            with self.assertRaises(ValueError):audit(self.d,mass)
    def test_not_causal(self):
        d=deepcopy(self.d);d["design"]="randomized"
        with self.assertRaises(ValueError):audit(d,100)
