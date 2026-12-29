import unittest
from fractions import Fraction as F
from r5013_paid_headroom import headroom
class HeadroomTests(unittest.TestCase):
    def test_base(self):self.assertAlmostEqual(float(headroom()["headroom"]),.7953,places=3)
    def test_common(self):self.assertEqual(headroom(),headroom(fresh_accept="0.5",hay_accept="0.5"))
    def test_paid_reversal(self):self.assertEqual(headroom(other_hay_paid="0.9")["ranking"],"fresh")
    def test_independent_acceptance(self):self.assertEqual(headroom(fresh_accept="1",hay_accept="0.7")["ranking"],"fresh")
    def test_tie(self):self.assertEqual(headroom(other_hay_paid=str(headroom()["headroom"]))["ranking"],"tie")
    def test_invalid(self):
        with self.assertRaises(ValueError):headroom(hay_accept="0")
if __name__=="__main__":unittest.main()
