import unittest,json
from nitrogen_source_audit import audit,DATA
class NitrogenStudyTests(unittest.TestCase):
    def setUp(self):self.data=json.loads(DATA.read_text())
    def test_rounding_residuals(self):
        self.assertEqual(audit(self.data)["total_minus_reconstructed_kg_rai"],{"0":-1,"16":0,"32":1,"64":0})
    def test_selected_differences(self):
        r=audit(self.data);self.assertEqual(r["selected_total_difference_32_minus_16_kg_rai"],97)
        self.assertEqual(r["selected_total_difference_64_minus_32_kg_rai"],525)
        self.assertEqual(r["selected_total_difference_64_minus_control_kg_rai"],1175)
    def test_no_annual_or_rate_inference(self):
        r=audit(self.data);self.assertIsNone(r["recommended_rate"]);self.assertIsNone(r["current_price"]);self.assertIsNone(r["current_profit"])
    def test_wrong_cuts_rejected(self):
        self.data["regrowth_cuts"]=5
        with self.assertRaises(ValueError):audit(self.data)
    def test_duplicate_rate(self):
        self.data["selected"].append(self.data["selected"][0])
        with self.assertRaises(ValueError):audit(self.data)
    def test_reject_local_observations(self):
        self.data["local_field_observations"].append({"unknown":True})
        with self.assertRaises(ValueError):audit(self.data)
if __name__=="__main__":unittest.main()
