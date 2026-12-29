import json,unittest
from dld2019_recordkeeping import audit,count,bounds,DATA
class RecordTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_counts(self):self.assertEqual(audit(self.d)["marginal_counts"],{"purchase_record":94,"field_calendar":106,"weather_check":137,"moisture_check":107})
    def test_joint(self):self.assertEqual(audit(self.d)["all_four_bounds"],[0,94])
    def test_pairs(self):
        a=audit(self.d);self.assertEqual(a["purchase_calendar_bounds"],[20,94]);self.assertEqual(a["weather_moisture_bounds"],[64,107])
    def test_invalid(self):
        with self.assertRaises(ValueError):bounds([181,5],180)
        with self.assertRaises(ValueError):count(52.5,180)
    def test_no_certification(self):
        a=audit(self.d);self.assertFalse(a["actual_joint_known"]);self.assertFalse(a["certification_known"])
if __name__=="__main__":unittest.main()
