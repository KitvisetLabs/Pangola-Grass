import unittest
from decimal import Decimal as D
class Isuwan2016PangolaDegradabilityStageScope(unittest.TestCase):
    def test_reported_stage_ranges(self):
        first=list(map(D,["68.00","69.52","68.74","69.55","66.84"]))
        regrowth=list(map(D,["69.33","66.54","65.39","67.49","66.06"]))
        self.assertEqual(max(first)-min(first),D("2.71"))
        self.assertEqual(max(regrowth)-min(regrowth),D("3.94"))
        self.assertNotEqual(first,regrowth)
    def test_age_origin_not_contradiction(self):
        seedling_age=30;days_after_planting=60
        self.assertEqual(seedling_age+days_after_planting,90)
        self.assertNotEqual(days_after_planting,seedling_age+days_after_planting)
if __name__=="__main__":unittest.main()
