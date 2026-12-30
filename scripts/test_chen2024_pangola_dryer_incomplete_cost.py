import unittest
from fractions import Fraction as F
from test_chen2024_pangola_dryer_weighted_fuel import totals
class Chen2024PangolaDryerIncompleteCostTests(unittest.TestCase):
    def test_failed_batch_fuel_can_remain_in_numerator(self):
        mass,fuel=totals(range(1,15))
        completed_mass,completed_fuel=totals([i for i in range(1,15) if i!=11])
        self.assertEqual(mass-completed_mass,F("1693.8"))
        self.assertEqual(fuel-completed_fuel,F("93.7"))
        success_only=completed_fuel*1000/completed_mass
        burdened=fuel*1000/completed_mass
        self.assertGreater(burdened,success_only)
        self.assertGreater(burdened,F("47.36"))
        self.assertLess(burdened,F("47.37"))
        self.assertEqual(burdened/success_only,F(1046,1)/F("952.3"))
