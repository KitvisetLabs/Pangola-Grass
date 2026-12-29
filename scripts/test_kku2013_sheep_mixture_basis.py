import unittest,json
from kku2013_sheep_mixture_basis import audit,DATA
class MixTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_simple(self):self.assertTrue(all(x["simple_near"] for x in audit(self.d)["rows"].values()))
    def test_dm_weighted(self):self.assertFalse(any(x["weighted_near"] for x in audit(self.d)["rows"].values()))
    def test_50(self):self.assertAlmostEqual(audit(self.d)["rows"]["0.5"]["dm_weighted"],10.226396,places=6)
    def test_no_actual(self):
        a=audit(self.d);self.assertFalse(a["raw_blend_basis_known"]);self.assertFalse(a["actual_quality_known"])
if __name__=="__main__":unittest.main()
