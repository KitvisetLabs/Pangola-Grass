import unittest,json
from decimal import Decimal as D
from kku2013_source_discrepancies import audit,DATA
class SourceTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_dm_direction(self):self.assertTrue(audit(self.d)["dm_table_increasing"])
    def test_cp45(self):
        a=audit(self.d);self.assertEqual(a["cp45_gap_pp"],D("1.0"));self.assertEqual(a["conditional_cp_yield_gap"],D("53.85"))
    def test_adf_scope(self):self.assertTrue(audit(self.d)["adf_significance_conflict"])
    def test_cross_citation(self):self.assertEqual(audit(self.d)["ndf_citing_gap"],D(".10"))
    def test_no_actual(self):self.assertFalse(audit(self.d)["actual_lot_known"])
if __name__=="__main__":unittest.main()
