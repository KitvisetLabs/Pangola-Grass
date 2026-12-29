import json,unittest
from dld2017_silage_quality import audit,recovery,DATA
class QualityTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_acid_share(self):
        a=audit(self.d);self.assertAlmostEqual(a["acid_total"],2.98)
        for x,y in zip(a["shares"],self.d["pangola"]["printed_shares"]):self.assertAlmostEqual(x,y,places=2)
    def test_range(self):
        a=audit(self.d);self.assertEqual(a["table_ph_range"],[3.48,3.78]);self.assertFalse(a["range_matches_text"])
    def test_dm_not_mass(self):
        a=audit(self.d);self.assertAlmostEqual(a["dm_concentration_pctpoint"],-1.04);self.assertIsNone(a["actual_dm_recovery"])
        self.assertNotEqual(recovery(100,100,31.57,30.53),recovery(100,80,31.57,30.53))
    def test_conditional_cost(self):self.assertAlmostEqual(audit(self.d)["conditional_cost_per_kg_dm"],1.25/.3053)
    def test_no_certification(self):
        a=audit(self.d);self.assertEqual((a["physical_score"],a["acid_score"]),(22,24));self.assertFalse(a["safety_or_market_certified"])
if __name__=="__main__":unittest.main()
