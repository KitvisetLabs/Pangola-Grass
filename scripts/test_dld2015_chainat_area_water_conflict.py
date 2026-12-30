import unittest
from fractions import Fraction as F
class ChainatAreaWaterConflict(unittest.TestCase):
    def test_grouped_area_lower_bound(self):
        counts=[116,38,14,3,2]
        self.assertEqual(sum(counts),173)
        lo=sum(x*y for x,y in zip(counts,[1,7,13,19,25]))
        hi=sum(x*y for x,y in zip(counts,[6,12,18,24,30]))
        self.assertEqual(lo,671)
        self.assertEqual(hi,1536)
        self.assertGreater(F(lo,173),F(365,100))
    def test_water_count_denominator(self):
        n=173;counts=[32,88,54]
        self.assertEqual(sum(counts),174)
        self.assertEqual([round(float(F(x,174)*100),1) for x in counts],[18.4,50.6,31.0])
        self.assertNotEqual([round(float(F(x,n)*100),1) for x in counts],[18.4,50.6,31.0])
if __name__=="__main__":unittest.main()
