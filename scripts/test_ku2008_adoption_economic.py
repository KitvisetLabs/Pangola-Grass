import unittest,json
from ku2008_adoption_economic import audit,DATA
class AdoptionTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_means_close(self):self.assertTrue(all(x["n"]==69 and x["reported_agrees"] for x in self.a["rows"].values()))
    def test_late_stage_counts(self):self.assertEqual([x["trial_or_adoption"] for x in self.a["rows"].values()],[5,4,3])
    def test_unpaired_bounds(self):self.assertEqual(self.a["intersection_bounds"],(0,3));self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
