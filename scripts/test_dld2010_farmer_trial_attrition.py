import unittest
from decimal import Decimal as D
from dld2010_farmer_trial_attrition import retained_share,binary_bounds
class TrialAttritionTests(unittest.TestCase):
    def test_actual_retention(self):self.assertEqual(retained_share(20,8),D(".4"))
    def test_hypothetical_unobserved_outcomes(self):
        self.assertEqual(binary_bounds(20,8,8),(D(".4"),D(1)))
        self.assertEqual(binary_bounds(20,8,0),(D(0),D(".6")))
    def test_missing_success(self):self.assertIsNone(binary_bounds(20,8,None))
if __name__=="__main__":unittest.main()
