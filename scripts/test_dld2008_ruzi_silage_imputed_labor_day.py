from decimal import Decimal as D,ROUND_HALF_UP
import unittest
class RuziImputedLaborDayTests(unittest.TestCase):
    def test_conditional_day_length_compatibility_not_observed_hours(self):
        hourly=D("140")/8
        cut=hourly*D("30")/1000
        self.assertEqual(cut.quantize(D(".01"),rounding=ROUND_HALF_UP),D(".53"))
        low=hourly*10/60;high=hourly*15/60
        self.assertTrue(low<=D("3.13")<=high)
        self.assertTrue(D("10.73")<D("3.13")*60/hourly<D("10.74"))
    def test_alternative_day_length_changes_imputation(self):
        hypothetical6h=D("140")*D("30")/(6*1000)
        self.assertEqual(hypothetical6h,D(".70"))
        self.assertNotEqual(hypothetical6h,D(".53"))
        self.assertIsNone(None) # actual paid labor hours absent
if __name__=="__main__":unittest.main()
