import unittest
from decimal import Decimal as D
from jica2013_storage_capital_estimate import compare
class StorageEstimateTests(unittest.TestCase):
    def test_reported_site_and_geometric_area(self):
        x=compare();self.assertEqual(x["derived_geometric_area"],D("78.975"));self.assertEqual(x["reported_floor_area"],x["reported_installed_site_area"]);self.assertEqual(x["difference"],D(".235"))
    def test_conditional_cost_estimates(self):
        x=compare();self.assertEqual(x["site_cost_estimate"],D("174262"));self.assertEqual(x["geometric_cost_estimate"],D("173745"));self.assertEqual(x["cost_difference"],D("517"))
    def test_no_paid_or_capacity_observation(self):
        x=compare();self.assertIs(x["actual_paid_cost"],False);self.assertIs(x["actual_stock_capacity"],False)
if __name__=="__main__":unittest.main()
