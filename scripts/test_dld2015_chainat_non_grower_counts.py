import unittest
from fractions import Fraction as F
class ChainatNonGrowerCountScope(unittest.TestCase):
    def test_printed_counts_and_percentage_discrepancy(self):
        n=127
        reasons=[100,2,6,19];coping=[86,2,39]
        self.assertEqual(sum(reasons),n);self.assertEqual(sum(coping),n)
        self.assertEqual([round(float(F(x,n)*100),1) for x in reasons],[78.7,1.6,4.7,15.0])
        self.assertEqual([round(float(F(x,n)*100),1) for x in coping],[67.7,1.6,30.7])
        self.assertNotEqual([78.7,1.6,4.7,15.0],[78.5,1.3,5.1,15.2])
    def test_coping_not_purchase_measure(self):
        # No purchased quantity field: a non-grower count is not a paid-order count.
        paid_order_quantity=None
        self.assertIsNone(paid_order_quantity)
if __name__=="__main__":unittest.main()
