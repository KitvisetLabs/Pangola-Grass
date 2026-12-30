import unittest
from decimal import Decimal as D
class Wong2012EthanolStageScopeTests(unittest.TestCase):
    def test_theoretical_vs_downstream(self):
        a,b,c=map(D,("18706.69","12654.31","1272.00"))
        self.assertGreater(a,b);self.assertGreater(b,c)
        self.assertEqual((100*c/a).quantize(D(".01")),D("6.80"))
        self.assertEqual((100*c/b).quantize(D(".01")),D("10.05"))
        self.assertGreater(D("2720.56"),c)
