import unittest
from decimal import Decimal as D
from jarq2008_energy_as_is_cost_scope import compare
class AsIsEnergyCostTests(unittest.TestCase):
    def test_historical_sample_conversion(self):
        x=compare();self.assertEqual(x["conditional_as_is_de"],D("9.26228"));self.assertEqual(x["conditional_as_is_me"],D("7.19899"))
        self.assertEqual(x["relative_cost_index_difference"].quantize(D(".0001")),D(".1099"))
    def test_normalized_index_only(self):
        x=compare();self.assertGreater(x["unit_cost_per_as_is_me"],x["wrong_dm_cost_index"])
        for k in ("actual_paid_price","actual_accepted_energy_verified","feeding_recommendation"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
