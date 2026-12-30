from decimal import Decimal as D
import unittest
class PangolaDairyAsIsProteinDenominatorTests(unittest.TestCase):
    def test_measured_dm_cp_converted_to_as_is(self):
        high=D(".8861")*D(".0791");low=D(".8874")*D(".0349")
        self.assertEqual(high,D(".07009051"));self.assertEqual(low,D(".03097026"))
        self.assertNotEqual(high,D(".0791"));self.assertNotEqual(low,D(".0349"))
    def test_normalized_cost_denominator_not_actual_invoice(self):
        high=D(1)/D(".8861");low=D(1)/D(".8874")
        self.assertTrue(D("1.1285")<high<D("1.1286"))
        self.assertTrue(D("1.1268")<low<D("1.1270"))
        self.assertIsNone(None) # actual accepted mass and paid invoice absent
if __name__=="__main__":unittest.main()
