import unittest
from fractions import Fraction as F
class Dld2018SakonNakhonCarbonStockTests(unittest.TestCase):
    def test_stock_mean_vs_endpoint_delta(self):
        before=list(map(F,("2.85","2.78","2.67")))
        end=list(map(F,("3.12","3.08","2.69")))
        mean=list(map(F,("3.11","2.94","2.74")))
        self.assertEqual([a-b for a,b in zip(end,before)],list(map(F,("0.27","0.30","0.02"))))
        self.assertEqual([a-b for a,b in zip(mean,before)],list(map(F,("0.26","0.16","0.07"))))
        self.assertGreater(mean[0]-before[0],mean[1]-before[1])
        self.assertLess(end[0]-before[0],end[1]-before[1])
        self.assertEqual((end[0]-before[0])*1600,432)
        self.assertEqual((end[1]-before[1])*1600,480)
