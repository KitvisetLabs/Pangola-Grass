import json,unittest
from dld2009_ruzi_container import audit,DATA
class ContainerTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_original(self):
        r=audit(self.d,assumed_uses=30);self.assertAlmostEqual(r["reusable_per_kg_dm"],13.34/15.43);self.assertEqual(r["arithmetic_lower"],"reusable")
    def test_halved(self):
        r=audit(self.d,assumed_uses=15);self.assertAlmostEqual(r["reusable_per_kg_dm"],26.68/15.43);self.assertEqual(r["arithmetic_lower"],"single")
    def test_capital(self):self.assertAlmostEqual(audit(self.d,assumed_uses=30)["implied_capital_rounded_input"],400.2)
    def test_no_transfer(self):
        r=audit(self.d,assumed_uses=30);self.assertFalse(r["pangola_transfer_valid"]);self.assertFalse(r["safety_or_procurement"])
        self.d["species"]="pangola"
        with self.assertRaises(ValueError):audit(self.d,assumed_uses=30)
    def test_invalid_use(self):
        with self.assertRaises(ValueError):audit(self.d,assumed_uses=0)
if __name__=="__main__":unittest.main()
