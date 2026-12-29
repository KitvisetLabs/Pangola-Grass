import json,unittest
from r5013_dm_cost import audit,DATA
class DmCostTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_conditional_ranking(self):
        a=audit(self.d,as_is_assumption=True)["cases"];self.assertLess(a["fresh"]["nominal_unit"],a["hay"]["nominal_unit"]);self.assertGreater(a["fresh"]["conditional_per_kg_dm"],a["hay"]["conditional_per_kg_dm"])
    def test_numbers(self):
        a=audit(self.d,as_is_assumption=True)["cases"];self.assertAlmostEqual(a["fresh"]["conditional_per_kg_dm"],.8/.2149);self.assertAlmostEqual(a["silage"]["conditional_per_kg_dm"],5)
    def test_mass_basis(self):
        a=audit(self.d,as_is_assumption=True)["cases"];self.assertAlmostEqual(a["fresh"]["conditional_cp_kg_per_kg_as_is"],.2149*.0811)
    def test_unknown(self):self.assertEqual(audit(self.d,as_is_assumption=None)["state"],"unit-basis-unresolved")
    def test_no_recovery(self):
        a=audit(self.d,as_is_assumption=True);self.assertFalse(a["matched_recovery_known"]);self.assertFalse(a["actual_market_known"])
if __name__=="__main__":unittest.main()
