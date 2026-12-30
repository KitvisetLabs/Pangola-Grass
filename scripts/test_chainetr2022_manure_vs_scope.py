import unittest
from decimal import Decimal as D
class Chainetr2022ManureVSTests(unittest.TestCase):
    def test_conditional_added_removed_denominators(self):
        observed=[("0.20","40.32"),("0.14","36.72"),("0.11","34.36")]
        ratios=[(D(y)*100/D(r)).quantize(D(".0001")) for y,r in observed]
        self.assertEqual(ratios,list(map(D,("0.4960","0.3813","0.3201"))))
        self.assertNotEqual(("manure","VS-degraded"),("plant","VS-added"))
