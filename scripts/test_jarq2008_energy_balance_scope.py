import unittest
from decimal import Decimal as D
from jarq2008_energy_balance_scope import compare
class EnergyBalanceTests(unittest.TestCase):
    def test_historical_energy_balance_and_sign_disagreement(self):
        x=compare();self.assertEqual(x["calculated_retention"],D("-35.8"));self.assertEqual(x["magnitude_difference"],D(".1"));self.assertIs(x["sign_disagreement"],True)
    def test_no_correction_or_market_feed_claim(self):
        x=compare()
        for k in ("corrected_source_verified","market_value_verified","feeding_recommendation"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
