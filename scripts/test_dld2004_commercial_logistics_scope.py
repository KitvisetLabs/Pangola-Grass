import unittest
from decimal import Decimal as D
class DLD2004LogisticsScopeTests(unittest.TestCase):
    def test_assessed_logistics_share(self):
        a,b=(D("1473.42")/D("3928.84"),D("2977.70")/D("4917.19"))
        self.assertEqual((a*100).quantize(D(".01")),D("37.50"))
        self.assertEqual((b*100).quantize(D(".01")),D("60.56"))
    def test_unmatched_product_calculation(self):
        self.assertEqual((D("1473.42")/D("14241.67")).quantize(D(".00001")),D(".10346"))
        self.assertEqual((D("2977.70")/D("4094.70")).quantize(D(".00001")),D(".72721"))
