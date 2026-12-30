import unittest
from decimal import Decimal as D
from kku2020_cattle_cost_component_scope import compare
class CattleComponentTests(unittest.TestCase):
    def test_reported_component_sum_and_residual(self):
        x=compare();self.assertEqual(x["sum_published_component_means"],D("41081.90"));self.assertEqual(x["unreconciled_difference"],D("118.01"))
    def test_purchased_roughage_not_full_cost_or_paid_pangola_lot(self):
        x=compare();self.assertEqual(x["roughage_purchase_mean"],D("319.07"))
        for k in ("roughage_full_cost_verified","matched_components_verified","paid_pangola_lot_verified"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
