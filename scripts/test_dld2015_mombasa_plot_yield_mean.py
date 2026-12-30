import unittest
from decimal import Decimal as D
class MombasaPlotYieldMean(unittest.TestCase):
    def test_four_plot_mean_conflicts(self):
        fresh=[25377,25211,23406,23738];dry=[4974,5043,4962,4890]
        self.assertEqual(D(sum(fresh))/4,D("24433"))
        self.assertEqual(D(sum(dry))/4,D("4967.25"))
        self.assertNotEqual(D(sum(fresh))/4,D("24435"))
        self.assertNotEqual(D(sum(dry))/4,D("4985"))
    def test_matched_historical_formula_sensitivity(self):
        self.assertEqual(D("24433")*2,D("48866"))
        self.assertEqual(D("24435")*2-D("24433")*2,D("4"))
if __name__=="__main__":unittest.main()
