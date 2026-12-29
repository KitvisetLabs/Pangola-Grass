import json,unittest
from pg_kc_awg_scope_boundary import audit,DATA
class ScopeTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def run_case(self,site=None,crop="rice",status="provisional-extraction-conflict"):
        return audit(self.d,site=site or self.d["site"],crop=crop,source_status=status)
    def test_conflict(self):
        a=self.run_case();self.assertEqual(a["difference"],"9637.81");self.assertAlmostEqual(float(a["relative_percent"]),11.7,places=1)
    def test_yield_conflict(self):
        a=self.run_case();self.assertAlmostEqual(float(a["implied_ton_rai"]),.04156,places=5);self.assertAlmostEqual(float(a["yield_ratio"]),9.62,places=2)
    def test_site(self):self.assertEqual(self.run_case(site=self.d["other_site"])["state"],"site-mismatch")
    def test_crop(self):self.assertEqual(self.run_case(crop="pangola")["state"],"crop-mismatch")
    def test_status(self):
        self.assertEqual(self.run_case(status="verified")["state"],"unverified-status");self.assertFalse(self.run_case()["eligible_actual"])
if __name__=="__main__":unittest.main()
