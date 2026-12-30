import unittest
from decimal import Decimal
from dld2006_calf_quality_rank_scope import compare
class QualityRankTests(unittest.TestCase):
    def test_selected_primary_rank_reversal(self):
        x=compare();self.assertEqual(x["protein_delta_pp_setaria_minus_pangola"],Decimal("1.18"));self.assertEqual(x["intake_delta_g_pangola_minus_setaria"],56);self.assertIs(x["protein_rank_reversed"],True)
    def test_no_extrapolation(self):
        x=compare()
        for key in ("paid_grade","nutrient_causal_effect_verified","market_demand_verified"):self.assertIs(x[key],False)
if __name__=="__main__":unittest.main()
