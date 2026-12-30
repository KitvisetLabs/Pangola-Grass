import unittest
from decimal import Decimal as D
from jica2013_storage_usable_volume_scope import compare
class StorageUsableTests(unittest.TestCase):
    def test_geometric_model_headroom(self):
        x=compare();self.assertEqual(x["gross_geometric_m3"],D("316.84"));self.assertEqual(x["unallocated_geometric_m3"],D(".94"));self.assertGreater(x["conditional_min_usable_fraction"],D(".997"))
    def test_conditional_loss_counterexample(self):
        x=compare();self.assertEqual(x["conditional_90pct_usable_tonnes"].quantize(D(".01")),D("73.12"));self.assertLess(x["conditional_90pct_usable_tonnes"],x["source_model_tonnes"])
    def test_no_actual_capacity_or_price(self):
        x=compare();self.assertIs(x["actual_safe_usable_capacity_verified"],False);self.assertIs(x["actual_paid_storage_verified"],False)
if __name__=="__main__":unittest.main()
