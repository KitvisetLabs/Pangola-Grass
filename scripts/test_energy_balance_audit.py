import unittest,json
from energy_balance_audit import DATA,audit
class EnergyAuditTests(unittest.TestCase):
    def setUp(self):self.data=json.loads(DATA.read_text())
    def test_energy_residual(self):
        r=audit(self.data);self.assertEqual(r["calculated_retention_kj_mbs_day"],"-35.8")
        self.assertEqual(r["printed_retention_kj_mbs_day"],"35.7")
        self.assertEqual(r["difference_calculated_minus_printed"],"-71.5")
    def test_sign_conflict(self):self.assertTrue(audit(self.data)["sign_mismatch"])
    def test_no_current_or_ration(self):
        r=audit(self.data)
        for key in ("current_lot_energy","current_price","ration_recommendation","biogas_yield"):self.assertIsNone(r[key])
    def test_invalid_input(self):
        self.data["energy_kj_mbs_day"]["heat"]="NaN"
        with self.assertRaises(ValueError):audit(self.data)
    def test_no_observation(self):
        self.data["current_lot_observations"].append({"unknown":True})
        with self.assertRaises(ValueError):audit(self.data)
if __name__=="__main__":unittest.main()
