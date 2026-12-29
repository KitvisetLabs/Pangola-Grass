import unittest
from decimal import Decimal as D
from lru2026_fresh_cv_scope import cv,cv_gap
class LoeiCvScopeTests(unittest.TestCase):
    def test_scale_invariance_conditional(self):
        self.assertEqual(cv(10,2),cv(4000,800))
    def test_reported_cv_gap(self):
        self.assertEqual(cv_gap(13.90,19.13),D("5.23"))
        self.assertEqual(cv_gap(19.14,19.13),D(".01"))
    def test_missing(self):self.assertIsNone(cv(None,2))
if __name__=="__main__":unittest.main()
