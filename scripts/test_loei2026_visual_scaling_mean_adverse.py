import unittest
from decimal import Decimal as D
class Loei2026VisualScalingTests(unittest.TestCase):
    def test_row_scaling_mismatch_beyond_display_precision(self):
        q=D("14.11");r=D(5780);e=D(".005")
        self.assertEqual(r-q*400,136)
        self.assertGreater(r-D(".5"),(q+e)*400)
    def test_first_dry_mean_and_cv(self):
        mean=D("9.16")/5
        self.assertEqual(mean,D("1.832"));self.assertEqual(mean*400,D("732.8"));self.assertGreater(abs(D("1.90")-mean),D(".01"))
        self.assertNotEqual(D("13.90"),D("19.13"))
