import json,unittest
from awg_g03u_inventory_timing import balance,DATA
class TimingTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def case(self,k):return balance(self.d["capacity"],self.d["init"],self.d[k],self.d["cost_per_incoming"])
    def test_same_different_timing(self):
        a,b=self.case("sequence_a"),self.case("sequence_b")
        self.assertEqual((a["incoming"],a["withdrawn"]),(b["incoming"],b["withdrawn"]));self.assertEqual((a["overflow"],b["overflow"]),(0,20));self.assertEqual((a["end"],b["end"]),(40,20))
    def test_mass(self):
        self.assertTrue(self.case("sequence_a")["mass_balanced"]);self.assertTrue(self.case("sequence_b")["mass_balanced"])
    def test_unserved(self):self.assertEqual(balance(60,0,[{"incoming":5,"withdraw":10}],2)["unserved"],5)
    def test_paid_basis(self):self.assertEqual(self.case("sequence_b")["synthetic_input_cost"],160)
    def test_no_market(self):self.assertFalse(self.case("sequence_b")["actual_market_or_quality_known"])
    def test_invalid(self):
        with self.assertRaises(ValueError):balance(10,11,[],2)
if __name__=="__main__":unittest.main()
