import unittest,json
from dld2017_cpy_mean import audit,DATA
class CPYTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_first_product(self):self.assertEqual(audit(self.d)["rows"]["y1-30"]["product"],"587.78274")
    def test_rounding(self):self.assertEqual([k for k,v in audit(self.d)["rows"].items() if v["rounding_overlap"]],["y1-60"])
    def test_prose_table(self):self.assertEqual(audit(self.d)["narrative_table_gap"],"0.45")
    def test_y2_30(self):self.assertEqual(audit(self.d)["rows"]["y2-30"]["product"],"773.39442")
    def test_no_raw_cost(self):
        a=audit(self.d);self.assertFalse(a["paired_raw_known"]);self.assertFalse(a["actual_cost_known"])
if __name__=="__main__":unittest.main()
