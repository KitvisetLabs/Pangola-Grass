import unittest
from dld2010_group_development_outcome import retention,all_criteria_met
class GroupDevelopmentOutcomeTests(unittest.TestCase):
    def test_different_events_not_retention(self):self.assertIsNone(retention(91,31,False))
    def test_matched_hypothetical(self):self.assertEqual(retention(10,5,True),.5)
    def test_incomplete_criteria_not_success(self):
        self.assertIsNone(all_criteria_met([True]*8))
        self.assertFalse(all_criteria_met([True]*8+[False]))
        self.assertTrue(all_criteria_met([True]*9))
if __name__=="__main__":unittest.main()
