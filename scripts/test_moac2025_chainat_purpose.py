import unittest,json
from moac2025_chainat_purpose import audit,DATA
class PurposeTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_sale_scope(self):self.assertEqual(self.a["forage_sale_category_label_tonnes"],5388);self.assertEqual(self.a["including_planting_material"],5640);self.assertTrue(self.a["headline_closes"])
    def test_own_use_separate(self):self.assertEqual(self.a["own_feed_label_tonnes"],10611)
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
