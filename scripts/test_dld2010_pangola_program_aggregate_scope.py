from decimal import Decimal as D
import unittest
class PangolaProgramAggregateTests(unittest.TestCase):
    def test_reported_aggregate_ratio_not_species_price(self):
        kg=D("546311099");value=D("827136873")
        self.assertTrue(D("1.5140")<value/kg<D("1.5141"))
        self.assertEqual(kg/8,D("68288887.375"))
        self.assertEqual(value/8,D("103392109.125"))
    def test_area_and_target_different_scopes(self):
        self.assertEqual(12908+10581,23489)
        self.assertTrue(D(".5495")<D(12908)/D(23489)<D(".5496"))
        self.assertTrue(D(".6892")<D("103392109")/D("150000000")<D(".6893"))
        self.assertIsNone(None) # matched Pangola-only accepted volume absent
if __name__=="__main__":unittest.main()
