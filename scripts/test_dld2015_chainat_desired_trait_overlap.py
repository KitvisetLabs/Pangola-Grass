import unittest
from fractions import Fraction as F
class ChainatDesiredTraitOverlap(unittest.TestCase):
    def test_multiple_response_intersections(self):
        n=300;q=227;y=204;p=215
        self.assertEqual((max(0,q+y-n),min(q,y)),(131,204))
        self.assertEqual((max(0,q+p-n),min(q,p)),(142,215))
        self.assertEqual((max(0,q+y+p-2*n),min(q,y,p)),(46,204))
        self.assertEqual(round(float(F(q,n)*100),1),75.7)
    def test_three_property_counts_not_paid_demand(self):
        # Synthetic set assignments demonstrate bounds, not actual households.
        n=300
        a=set(range(227));b=set(range(96,300));c=set(range(0,85))|set(range(170,300))
        self.assertEqual((len(a),len(b),len(c)),(227,204,215))
        self.assertEqual(len(a&b&c),57)
if __name__=="__main__":unittest.main()
