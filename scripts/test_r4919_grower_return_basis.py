import unittest,json
from r4919_grower_return_basis import audit,DATA
class GrowerReturnTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_fresh_product(self):self.assertEqual(self.r["groups"]["fresh"]["product_means"],8260.17)
    def test_hay_product(self):self.assertEqual(self.r["groups"]["hay"]["product_means"],9172.13)
    def test_remainder(self):self.assertTrue(all(g["remainder_gap"]==0 for g in self.r["groups"].values()))
    def test_difference(self):self.assertEqual(self.r["hay_minus_fresh_remainder"],8.26)
    def test_price_conflict(self):self.assertEqual(self.r["hay_price_source_gap"],.01)
    def test_no_causal(self):self.assertFalse(self.r["causal_ranking_supported"])
if __name__=="__main__":unittest.main(verbosity=2)
