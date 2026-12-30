from decimal import Decimal as D
import unittest
class PangolaWarehouseWorkingCapitalTests(unittest.TestCase):
    def test_conditional_nominal_capacity_denominator(self):
        capital=D("1750000");capacity=D("25000");area=D("500")
        self.assertEqual(capital/capacity,D("70"))
        self.assertEqual(capacity/area,D("50"))
    def test_grade_a_assumption_not_equivalent_to_lower_grade_context(self):
        capital=D("1750000");capacity=D("25000")
        self.assertEqual(capacity*D("80")-capital,D("250000"))
        self.assertEqual(capacity*D("90")-capital,D("500000"))
        self.assertIsNone(None) # actual grade mix/paid purchased quantity absent
if __name__=="__main__":unittest.main()
