import unittest,json
from r5017_energy_audit import audit,DATA
class R5017Tests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text());self.r=audit(self.d)
    def test_adf(self):self.assertEqual(self.r["adf_difference_pp"],.36)
    def test_closure(self):self.assertEqual(self.r["energy_closure"],0)
    def test_formula(self):self.assertAlmostEqual(self.r["formula_me"],2.1648)
    def test_implied(self):self.assertAlmostEqual(self.r["implied_intake"],5.2972)
    def test_basis_negative(self):self.assertNotAlmostEqual(self.r["voluntary_ratio"],2.12,places=2)
    def test_target_not_actual(self):self.assertNotAlmostEqual(self.r["collection_target"],self.r["implied_intake"],places=2);self.assertTrue(self.r["unresolved_individual_denominator"])
if __name__=="__main__":unittest.main(verbosity=2)
