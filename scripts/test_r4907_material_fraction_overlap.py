import unittest
from decimal import Decimal as D
class R4907MaterialOverlapTests(unittest.TestCase):
    def test_selected_fraction_overlap(self):
        for a,c,l in [("36.23","32.37","3.86"),("36.07","32.32","3.75"),("38.52","34.83","3.69")]:
            a,c,l=map(D,(a,c,l));self.assertEqual(a,c+l);self.assertEqual(a+c+l,2*a)
        self.assertEqual(D("32.37")-D("32.32"),D(".05"))
