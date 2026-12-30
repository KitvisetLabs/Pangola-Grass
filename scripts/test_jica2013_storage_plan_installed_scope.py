import unittest
from decimal import Decimal as D
from jica2013_storage_plan_installed_scope import compare
class PlanInstalledTests(unittest.TestCase):
    def test_historical_plan_versus_installed_report(self):
        x=compare();self.assertEqual(x["difference_area"],D("41.79"));self.assertEqual(x["plan_rate"],D(2200));self.assertEqual(x["conditional_difference_cost"],D(91938))
    def test_not_paid_cost_or_independent_enterprise(self):
        x=compare()
        for k in ("budget_sheet_is_paid_invoice","actual_final_cost_verified","actual_independent_business"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
