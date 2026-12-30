from fractions import Fraction
import unittest
class RuziStorageQualityTests(unittest.TestCase):
    def test_quality_category_aggregate_not_stable_all(self):
        month1={23:2,19:2,8:1};month3={19:4,8:1}
        mean=lambda dist: Fraction(sum(s*n for s,n in dist.items()),sum(dist.values()))
        self.assertEqual(mean(month1),Fraction("18.4"))
        self.assertEqual(mean(month3),Fraction("16.8"))
        self.assertEqual(mean(month3)-mean(month1),Fraction("-1.6"))
    def test_consumed_not_measured_quality(self):
        observed={1:5,3:5,5:None}
        self.assertEqual(observed[3],5)
        self.assertIsNone(observed[5])
        self.assertNotEqual(observed[5],0)
if __name__=="__main__":unittest.main()
