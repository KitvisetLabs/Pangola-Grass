import unittest
from decimal import Decimal as D
from dld2010_hay_grade_spread import differential,implied_bale_mass,paid_net
class HayGradeSpreadTests(unittest.TestCase):
    def test_historical_spread(self):
        self.assertEqual(differential(5,4),D(1));self.assertEqual(differential(5,4.5),D(".5"))
        self.assertEqual(differential(100,80),D(20));self.assertEqual(differential(100,90),D(10))
    def test_implied_mass_not_measurement(self):
        self.assertEqual(implied_bale_mass(80,4),D(20))
        self.assertEqual(implied_bale_mass(90,4.5),D(20))
        self.assertEqual(implied_bale_mass(100,5),D(20))
    def test_no_paid_margin_without_match(self):
        self.assertIsNone(paid_net(None,100,80,10))
        self.assertIsNone(paid_net(20,100,80,None))
if __name__=="__main__":unittest.main()
