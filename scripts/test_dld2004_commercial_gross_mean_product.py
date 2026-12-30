import unittest
from decimal import Decimal as D
class DLD2004GrossMeanProductTests(unittest.TestCase):
    def test_display_rounding_does_not_close_gap(self):
        for q,p,gap,gross in [("14241.67",".58","191.4186","8068.75"),("4094.70","2.23","65.821","9065.36"),("4094.70","2.24","106.768","9065.36")]:
            q,p,gap,gross=map(D,(q,p,gap,gross));e=D(".005")
            self.assertEqual(q*p-gross,gap)
            self.assertGreater((q-e)*(p-e),gross+e)
    def test_mean_product_counterexample(self):
        q,p=(D(1),D(3)),(D(3),D(1))
        self.assertEqual(sum(a*b for a,b in zip(q,p))/2,D(3))
        self.assertEqual(sum(q)/2*sum(p)/2,D(4))
