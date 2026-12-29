import unittest,json
from silage_endpoint_audit import DATA,audit
class SilageTests(unittest.TestCase):
    def setUp(self):self.data=json.loads(DATA.read_text())
    def test_endpoint_changes(self):
        r=audit(self.data);self.assertEqual(r["ph_change_18_to_21"],"-0.10");self.assertEqual(r["lactate_pct_dm_change_18_to_21"],"0.43")
        self.assertTrue(r["last_observed_ph_group_differs"]);self.assertTrue(r["last_observed_lactate_group_differs"])
    def test_concentration_not_mass(self):
        r=audit(self.data);self.assertEqual(r["dm_concentration_pp_change_0_to_21"],"-5.4");self.assertIsNone(r["actual_dm_mass_loss_kg"])
    def test_no_stability_release(self):
        r=audit(self.data);self.assertFalse(r["stability_established"]);self.assertFalse(r["feed_safety_verified"]);self.assertFalse(r["release_authorized"]);self.assertIsNone(r["current_price"])
    def test_missing_or_duplicate_day(self):
        self.data["selected"].append(self.data["selected"][0])
        with self.assertRaises(ValueError):audit(self.data)
    def test_no_fabricated_mass(self):
        self.data["actual_matched_bag_mass_kg"]=30
        with self.assertRaises(ValueError):audit(self.data)
    def test_no_actual_lot(self):
        self.data["current_lot_observations"].append({"unknown":True})
        with self.assertRaises(ValueError):audit(self.data)
if __name__=="__main__":unittest.main()
