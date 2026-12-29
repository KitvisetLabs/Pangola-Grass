import json,unittest
from r5013_return_scope import audit,DATA
class R5013Tests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_g1_conflict(self):
        a=audit(self.d)["cases"]["g1-other-roughage"];self.assertEqual(a["component_cost"],"28514.61");self.assertEqual(a["implied_cost_from_reported_return"],"28611.17");self.assertEqual(a["return_using_printed_cost"],"6070.92")
    def test_g4(self):
        a=audit(self.d)["cases"]["g4-pangola-hay"];self.assertEqual(a["component_cost"],"30849.3");self.assertEqual(a["return_using_printed_cost"],"5501.9");self.assertEqual(a["reported_return"],"5501.85")
    def test_preserve_prose(self):self.assertEqual(audit(self.d)["cases"]["g1-other-roughage"]["prose_cost"],"28607.9")
    def test_no_full_or_local(self):
        a=audit(self.d);self.assertFalse(a["full_profit_known"]);self.assertFalse(a["actual_local_pangola_transaction"])
if __name__=="__main__":unittest.main()
