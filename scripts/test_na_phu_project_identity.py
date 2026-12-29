import unittest,json
from na_phu_project_identity import audit,DATA
class ProjectIdentityTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_exact_survey(self):self.assertEqual(audit(self.d,("Ban Pa Pho Moo10 to Nong Chum","public-water-storage"))["stage"],"survey-preparation")
    def test_exact_award(self):self.assertEqual(audit(self.d,("Ban Pa Chik Moo6","domestic-surface-water-distribution"))["stage"],"winner-announcement")
    def test_no_cross_purpose(self):self.assertIsNone(audit(self.d,("Ban Pa Pho Moo10 to Nong Chum","domestic-surface-water-distribution"))["stage"])
    def test_nong_yai_distinct(self):self.assertEqual(audit(self.d,("Nong Yai","community-planning-water-and-landscape"))["stage"],"consultation")
    def test_even_award_not_supply(self):
        self.assertIsNone(audit(self.d,("Ban Pa Chik Moo6","domestic-surface-water-distribution"))["actual_farm_supply"])
if __name__=="__main__":unittest.main()
