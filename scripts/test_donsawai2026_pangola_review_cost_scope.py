import unittest
from decimal import Decimal as D
class Donsawai2026PangolaReviewCostScope(unittest.TestCase):
    def test_review_arithmetic_and_period_sensitivity(self):
        stated=D(600+300+1200+500+600)
        self.assertEqual(stated,D(3200))
        self.assertEqual(D(3*40*100)-stated,D(8800))
        counter=stated+D(2*(500+600))
        self.assertEqual(counter,D(5400))
        self.assertEqual(D(12000)-counter,D(6600))
    def test_period_revenue_not_collections(self):
        self.assertEqual(D(5*40*100),D(20000))
        collected=None
        self.assertIsNone(collected)
if __name__=="__main__":unittest.main()
