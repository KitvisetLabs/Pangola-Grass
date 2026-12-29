import unittest
from decimal import Decimal as D
from dld2005_2008_hay_protein_scope import mean_gap,nonnegative_mean_upper_share,observed_pass_share
class ProteinAggregateTests(unittest.TestCase):
    def test_historical_aggregate_math(self):
        self.assertEqual(mean_gap(4.3,8),D("3.7"))
        self.assertEqual(nonnegative_mean_upper_share(4.3,8),D(".5375"))
    def test_mean_not_actual_pass_fraction(self):
        self.assertEqual(observed_pass_share([4.3,4.3],8),D(0))
        self.assertEqual(observed_pass_share([.6,8],8),D(".5"))
        self.assertIsNone(observed_pass_share(None,8))
    def test_invalid_nonnegative_assumption(self):
        with self.assertRaises(ValueError):observed_pass_share([-1,9],8)
if __name__=="__main__":unittest.main()
