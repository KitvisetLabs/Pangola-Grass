import unittest
from decimal import Decimal as D
from dld2010_chainat_postharvest import postharvest_share,allocated_cost
class ChainatPostharvestTests(unittest.TestCase):
    def test_historical_postharvest_shares(self):
        a=postharvest_share(1425,760,6055)
        b=postharvest_share(3375,1800,9475)
        self.assertEqual(a,D(2185)/D(6055));self.assertEqual(b,D(5175)/D(9475))
        self.assertGreater(b,a)
    def test_produced_not_accepted(self):
        self.assertIsNone(allocated_cost(6055,None))
        self.assertIsNone(allocated_cost(9475,0))
    def test_inconsistent_cost(self):
        with self.assertRaises(ValueError):postharvest_share(100,100,199)
if __name__=="__main__":unittest.main()
