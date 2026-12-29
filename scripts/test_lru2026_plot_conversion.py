import unittest
from decimal import Decimal as D
from lru2026_plot_conversion import plot_equivalent,conversion_residual
class LoeiPlotConversionTests(unittest.TestCase):
    def test_consistent_selected_values(self):
        self.assertEqual(plot_equivalent(2.25,4),D(900))
        self.assertEqual(conversion_residual(15.32,4,6130),D(2))
    def test_fresh_second_cut_residual(self):
        self.assertEqual(plot_equivalent(14.11,4),D(5644))
        self.assertEqual(conversion_residual(14.11,4,5780),D(136))
    def test_missing_source(self):self.assertIsNone(conversion_residual(14.11,None,5780))
if __name__=="__main__":unittest.main()
