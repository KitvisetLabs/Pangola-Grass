import unittest
from decimal import Decimal
from quality_basis_audit import historical_comparison,cp_mass_from_dm
class QualityBasisTests(unittest.TestCase):
    def test_historical_difference(self):
        self.assertEqual(historical_comparison()["cp_pct_dm_difference"],"0.03")
    def test_historical_normalized_basis(self):
        self.assertEqual(historical_comparison()["illustrative_cp_kg_per_100_kg_dm_at_150"],"6.45")
        self.assertEqual(historical_comparison()["illustrative_cp_kg_per_100_kg_dm_at_500"],"6.48")
    def test_scaling(self):
        self.assertEqual(cp_mass_from_dm(200,"6.45"),Decimal("12.9"))
    def test_invalid(self):
        for args in ((-1,6),(0,6),(100,101),(100,-1),(100,"nan"),(True,6)):
            with self.assertRaises(ValueError):cp_mass_from_dm(*args)
    def test_market_and_lot_unknown(self):
        r=historical_comparison()
        self.assertTrue(all(r[k] is None for k in ("current_lot_cp","current_market_price","current_cost_per_protein_kg")))
if __name__=="__main__":unittest.main()
