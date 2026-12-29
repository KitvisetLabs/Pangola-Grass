import unittest,json
from kku2013_sheep_fcr_scope import audit,DATA
class SheepTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_ratio(self):
        a=audit(self.d)["rows"];self.assertEqual(a["T1"]["mean_ratio"],18.25);self.assertEqual(a["T1"]["reported_fcr"],30.4)
    def test_duration(self):
        a=audit(self.d)["rows"]["T4"];self.assertAlmostEqual(a["gain_per_70d"],57.142857,places=6);self.assertAlmostEqual(a["gain_per_84d"],47.619048,places=6)
    def test_all_differ(self):self.assertTrue(all(v["mean_ratio"]!=v["reported_fcr"] for v in audit(self.d)["rows"].values()))
    def test_unknown(self):
        a=audit(self.d);self.assertFalse(a["raw_paired_known"]);self.assertFalse(a["actual_market_known"])
if __name__=="__main__":unittest.main()
