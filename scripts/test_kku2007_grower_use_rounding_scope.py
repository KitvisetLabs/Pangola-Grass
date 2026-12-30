import unittest
from decimal import Decimal as D
from kku2007_grower_use_rounding_scope import compare
class UseRoundingTests(unittest.TestCase):
    def test_conditional_count_candidates(self):
        x=compare();self.assertEqual(x["own_and_sale"],[66]);self.assertEqual(x["own_only"],[]);self.assertEqual(x["sale_only"],[4]);self.assertEqual(x["candidate_own_only_if_60"],D("46.2"))
    def test_not_reconstructed_observation(self):
        x=compare();self.assertIs(x["raw_counts_verified"],False);self.assertIs(x["paid_lots_verified"],False)
if __name__=="__main__":unittest.main()
