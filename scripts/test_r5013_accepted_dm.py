import json,unittest
from fractions import Fraction as F
from r5013_accepted_dm import compare,DATA
class AcceptedTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def case(self,f,h):return compare(self.d,as_is=True,fresh_accept=f,hay_accept=h)
    def test_threshold(self):
        a=self.case("1","1");self.assertAlmostEqual(float(F(a["hay_relative_threshold"])),.7587,places=4);self.assertEqual(a["lower"],"hay")
    def test_reversal(self):self.assertEqual(self.case("1",".7")["lower"],"fresh")
    def test_equal_fraction(self):self.assertEqual(self.case(".7",".7")["lower"],"hay")
    def test_exact_tie(self):
        t=self.case("1","1")["hay_relative_threshold"];self.assertEqual(self.case("1",t)["lower"],"tie")
    def test_unknown_or_zero(self):
        self.assertEqual(self.case("1",None)["state"],"unresolved");self.assertEqual(self.case("1","0")["state"],"no-comparable-accepted-output")
        self.assertEqual(compare(self.d,as_is=None,fresh_accept="1",hay_accept="1")["state"],"unresolved")
    def test_invalid(self):
        with self.assertRaises(ValueError):self.case("1","1.01")
if __name__=="__main__":unittest.main()
