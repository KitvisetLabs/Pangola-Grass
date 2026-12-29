import json,unittest
from awg_g03x_dependence import audit,DATA
class DependenceTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_unknown_defaults_independent(self):
        a=audit(self.d);self.assertLess(a["low"],0);self.assertGreater(a["high"],0);self.assertEqual(a["ranking"],"unresolved")
    def test_common_only_hypothetical(self):
        a=audit(self.d,"hypothetical-common");self.assertLess(a["high"],0);self.assertAlmostEqual(a["low"],-1.797,places=3);self.assertFalse(a["actual_dependence_known"])
    def test_same_range_not_same_fraction(self):self.assertNotEqual(audit(self.d)["ranking"],audit(self.d,"hypothetical-common")["ranking"])
    def test_unrecognized_assumption(self):self.assertEqual(audit(self.d,"asserted"),audit(self.d))
    def test_zero_block(self):
        self.d["hypothetical_acceptance"]=["0","0.8"]
        with self.assertRaises(ValueError):audit(self.d)
if __name__=="__main__":unittest.main()
