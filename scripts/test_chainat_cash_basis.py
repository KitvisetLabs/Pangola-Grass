import unittest,json
from chainat_cash_basis import audit,unit_cash,DATA
class ChainatTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_first(self):self.assertAlmostEqual(self.r["first"]["cash_per_hay_kg"],3.1868)
    def test_later(self):self.assertAlmostEqual(self.r["later"]["cash_per_hay_kg"],2.1056)
    def test_dm(self):self.assertAlmostEqual(self.r["first"]["hypothetical_DM_cash_per_kg"],3.7492)
    def test_loss(self):self.assertGreater(self.r["later"]["hypothetical_10pct_loss_DM_cash_per_kg"],self.r["later"]["hypothetical_DM_cash_per_kg"])
    def test_no_full_cost(self):self.assertFalse(self.r["first"]["full_cost_known"])
    def test_zero(self):
        with self.assertRaises(ValueError):unit_cash(6055,1900,.85,1)
if __name__=="__main__":unittest.main(verbosity=2)
