import unittest
from fractions import Fraction as F
ROWS=[("282.5","90.8"),("295.6","19.5"),("204.5","193"),("318.4","73.5"),("330.8","95.1"),("326","31.7"),("264.1","27.4"),("292.7","72.8"),("257.8","37.5"),("245.6","88.6"),("282.3","93.7"),("292.8","97.3"),("256","79.3"),("313.6","45.8")]
def totals(ids):
    return sum(6*F(ROWS[i-1][0]) for i in ids),sum(F(ROWS[i-1][1]) for i in ids)
class Chen2024PangolaDryerWeightedFuelTests(unittest.TestCase):
    def test_ratio_of_sums_and_incomplete_scope(self):
        self.assertEqual(totals(range(1,15)),(F("23776.2"),1046))
        self.assertEqual(totals([i for i in range(1,15) if i!=11]),(F("22082.4"),F("952.3")))
        self.assertEqual(totals((1,3,7,9,10)),(7527,F("437.3")))
        self.assertEqual(totals((2,4,5,6,8)),(9381,F("292.6")))
        self.assertEqual(totals((11,12,13,14)),(F("6868.2"),F("316.1")))
        self.assertGreater(1046*1000/F("23776.2"),F("43.99"))
        self.assertLess(F("952.3")*1000/F("22082.4"),F("43.13"))
