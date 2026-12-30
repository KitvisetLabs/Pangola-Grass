from fractions import Fraction
import unittest
class RuziPlannedSampleTests(unittest.TestCase):
    def test_coverage_not_complete(self):
        farmers=5;planned_windows={1,3,6};observed_windows={1,3}
        planned=farmers*len(planned_windows);observed=farmers*len(observed_windows)
        self.assertEqual((planned,observed,planned-observed),(15,10,5))
        self.assertEqual(Fraction(observed,planned),Fraction(2,3))
    def test_missing_window_not_zero_quality(self):
        measured={1:5,3:5,6:None}
        self.assertIsNone(measured[6])
        self.assertNotEqual(measured[6],0)
if __name__=="__main__":unittest.main()
