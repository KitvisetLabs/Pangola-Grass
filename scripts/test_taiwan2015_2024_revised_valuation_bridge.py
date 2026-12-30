import unittest
from fractions import Fraction as F
class Taiwan2015To2024RevisedValuationBridgeTests(unittest.TestCase):
    def test_revised_baseline_and_sparse_series(self):
        rows={2015:(188808,1046,197493),2016:(178520,1040,185661),2017:(212628,1050,223260),2018:(209512,1040,217892),2019:(211300,1050,221865),2020:(217760,1050,228649),2021:(208528,1050,218954),2022:(202608,1050,212738),2024:(201544,1080,217667)}
        self.assertNotIn(2023,rows)
        self.assertEqual(min(x[1] for x in rows.values()),1040)
        self.assertEqual(max(x[1] for x in rows.values()),1080)
        self.assertGreater(F(rows[2024][2],rows[2015][2]),F("1.10"))
        self.assertLess(F(rows[2024][2],987464),F("0.23"))
        self.assertGreater(F(rows[2024][1],rows[2015][1]),1)
        self.assertGreater(F(rows[2015][2],1026608),F("0.19"))
