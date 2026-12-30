import unittest
from decimal import Decimal as D
from jarq2008_cage_recovery_variation_scope import compare
class CageRecoveryTests(unittest.TestCase):
    def test_table_prose_sd_different(self):
        x=compare();self.assertEqual(x["sd_difference_pp"],D("2.0"));self.assertEqual(x["reported_recovery_range_pp"],D("6.1"))
        self.assertLess(x["table_cage2_cv_pct"],x["source_cv_upper_pct"]);self.assertGreater(x["prose_cage_cv_pct"],x["source_cv_upper_pct"])
    def test_no_calibration_correction_or_carbon_claim(self):
        x=compare()
        for k in ("corrected_calibration_verified","market_or_carbon_claim_verified","feeding_recommendation"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
