import unittest
from fractions import Fraction as F
class DLD2015IncomeDebtMissingness(unittest.TestCase):
    def test_response_overlap_bounds(self):
        n=300;income=n-29;debt=n-82
        self.assertEqual((income,debt),(271,218))
        self.assertEqual((max(0,income+debt-n),min(income,debt)),(189,218))
        self.assertEqual(F(300,2527)*100,F(30000,2527))
    def test_nonidentification_of_paired_ratio(self):
        # Hypothetical respondent sets only. Neither margin identifies overlap.
        income=set(range(271))
        self.assertEqual(len(income&set(range(218))),218)
        self.assertEqual(len(income&set(range(82,300))),189)
if __name__=="__main__":unittest.main()
