import unittest
from fractions import Fraction as F
class Donsawai2026PangolaDatedPriceMassScope(unittest.TestCase):
    def test_unpaired_bale_mass_price_bounds(self):
        lo=F(100,18);hi=F(150,16)
        self.assertEqual(lo,F(50,9));self.assertEqual(hi,F(75,8))
        self.assertLess(lo,6);self.assertGreater(hi,9)
    def test_historical_bale_count_mass_not_paid_weight(self):
        self.assertEqual((40*16,50*18),(640,900))
        self.assertEqual((120*16,120*18),(1920,2160))
        actual_paid_weight=None
        self.assertIsNone(actual_paid_weight)
if __name__=="__main__":unittest.main()
