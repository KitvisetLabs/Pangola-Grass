from decimal import Decimal as D
import unittest
class PangolaHistoricalQualitySurveyTests(unittest.TestCase):
    def test_reported_mean_reference_gap_only(self):
        mean=D("4.30");spread=D("1.91");ref=D("8.0")
        self.assertEqual(ref-mean,D("3.70"))
        self.assertEqual(mean/ref,D(".5375"))
        self.assertEqual(mean+spread,D("6.21"))
        self.assertLess(mean+spread,ref)
    def test_mean_not_compliance_fraction(self):
        a=[D("4.3"),D("4.3")]
        b=[D(".6"),D("8.0")]
        self.assertEqual(sum(a)/2,sum(b)/2)
        self.assertNotEqual(sum(x>=8 for x in a),sum(x>=8 for x in b))
        self.assertIsNone(None) # actual sample n/spread type absent
if __name__=="__main__":unittest.main()
