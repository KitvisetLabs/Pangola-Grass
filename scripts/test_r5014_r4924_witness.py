import json,unittest
from r5014_r4924_witness import audit,DATA
class WitnessTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_distinct_roles(self):
        a=audit(self.d);self.assertTrue(a["same_batch_reported"]);self.assertFalse(a["independent_replication_established"])
    def test_prediction_minus_measured(self):
        x=audit(self.d)["differences_prediction_minus_measured"];self.assertAlmostEqual(x["tdn"],-.07);self.assertAlmostEqual(x["cp_digestibility"],15.52);self.assertAlmostEqual(x["n_balance"],2.72)
    def test_balance_rounding(self):
        x=audit(self.d)["rows"];self.assertEqual(x["first"]["arithmetic"],"24.87");self.assertEqual(x["last"]["arithmetic"],"49.18")
    def test_unit_and_quality(self):
        x=audit(self.d);self.assertFalse(x["table_unit_resolved"]);self.assertFalse(x["actual_local_quality_known"])
if __name__=="__main__":unittest.main()
