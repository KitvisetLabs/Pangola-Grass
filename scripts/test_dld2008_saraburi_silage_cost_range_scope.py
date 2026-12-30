import unittest
from decimal import Decimal as D
from dld2008_saraburi_silage_cost_range_scope import compare
class SilageCostRangeTests(unittest.TestCase):
    def test_abstract_table_range_disagreement(self):
        x=compare();self.assertEqual(x["min_difference"],D("3.17"));self.assertEqual(x["max_difference"],D(".12"));self.assertEqual(x["conditional_table_kg_cost_range"],(D("1.0165"),D("1.046")))
    def test_no_corrected_cost_or_paid_lot(self):
        x=compare()
        for k in ("corrected_source_verified","actual_paid_accepted_lot","current_cost_verified"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
