import unittest
from decimal import Decimal as D
from kku2007_grower_training_accounting_scope import compare
class TrainingScopeTests(unittest.TestCase):
    def test_reported_mean_and_conditional_counts(self):
        x=compare();self.assertEqual(x["difference"],D(".39"));self.assertEqual(x["conditional_training_totals"],[348,349]);self.assertEqual(x["conditional_visit_totals"],[399])
    def test_activity_does_not_establish_capability(self):
        x=compare()
        for k in ("accounting_application_demonstrated","storage_application_demonstrated","financial_causal_effect_verified"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
