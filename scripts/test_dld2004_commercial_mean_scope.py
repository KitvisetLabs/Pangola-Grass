import unittest
from decimal import Decimal as D
class DLD2004CommercialMeanScopeTests(unittest.TestCase):
    def test_sample_partition(self):
        self.assertEqual(8+4+25+8,45)
        self.assertEqual((8+4,25+8),(12,33))
    def test_displayed_precision_not_enough(self):
        for q,n,annual in [("2500.00","5.67","14241.67"),("890.45","4.64","4094.70")]:
            q,n,annual=map(D,(q,n,annual));e=D(".005")
            self.assertFalse((q-e)*(n-e)-e<=annual<=(q+e)*(n+e)+e)
