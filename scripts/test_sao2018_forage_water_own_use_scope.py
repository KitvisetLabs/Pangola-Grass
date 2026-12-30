import unittest
from fractions import Fraction as F
class SAO2018ForageWaterOwnUseScope(unittest.TestCase):
    def test_conditional_water_subset(self):
        self.assertEqual(10+14,24)
        self.assertEqual(F(24,67),F(24,67))
        self.assertNotEqual(F(24,67),F(24,112))
        self.assertEqual(67-24,43)
    def test_manure_own_use_not_sales(self):
        self.assertEqual(22+74+12,108)
        self.assertEqual(112-108,4)
        self.assertEqual(F(22,112),F(11,56))
        self.assertNotEqual(F(22,108),F(22,112))
if __name__=="__main__":unittest.main()
