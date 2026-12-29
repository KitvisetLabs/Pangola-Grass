import json,unittest
from awg_g03t_utilization import gate,DATA
class UtilizationTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def g(self,a,b,n):return gate(self.d,reusable_fraction=a,single_fraction=b,assumed_uses=n)
    def test_full(self):
        self.assertEqual(self.g("1","1",19)["minimum_strictly_lower_uses"],19);self.assertFalse(self.g("1","1",18)["at_assumed_uses_lower"])
    def test_accepted_fraction(self):
        self.assertEqual(self.g(".8","1",24)["minimum_strictly_lower_uses"],24);self.assertTrue(self.g(".8","1",24)["at_assumed_uses_lower"]);self.assertFalse(self.g(".8","1",23)["at_assumed_uses_lower"])
    def test_both_fractions(self):self.assertEqual(self.g(".8",".8",19)["minimum_strictly_lower_uses"],19)
    def test_exact_equality_is_not_lower(self):
        self.d={"capital":"10","reusable_dm":"1","single_cost":"1","single_dm":"1"}
        self.assertEqual(self.g("1","1",10)["minimum_strictly_lower_uses"],11);self.assertFalse(self.g("1","1",10)["at_assumed_uses_lower"])
    def test_unknown(self):
        self.assertEqual(self.g(None,"1",30)["state"],"insufficient-basis");self.assertFalse(self.g("1","1",30)["actual_transfer"])
    def test_invalid(self):
        with self.assertRaises(ValueError):self.g("0","1",30)
if __name__=="__main__":unittest.main()
