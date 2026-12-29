import unittest,json
from residue_screen import DATA,audit,residue_screen
class ResidueTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(DATA.read_text())
        self.fixture=dict(evidence_class="synthetic",feed_and_soil_priorities_reviewed=True,total_dry_kg=100,feed_reserved_kg=65,soil_return_reserved_kg=25,other_reserved_kg=5)
    def test_historical_rounding_and_surface(self):
        r=audit(self.data);self.assertEqual(r["sum_layers_MgC_rai"],"0.013");self.assertEqual(r["sum_minus_printed_MgC_rai"],"0.001");self.assertTrue(r["surface_decline"]);self.assertFalse(r["carbon_credit_verified"])
    def test_explicit_reserved_mass(self):
        r=residue_screen(self.fixture);self.assertEqual(r["candidate_dry_kg"],"5");self.assertFalse(r["diversion_authorized"])
    def test_missing_not_zero(self):
        self.assertIsNone(residue_screen(self.fixture|{"soil_return_reserved_kg":None})["candidate_dry_kg"])
    def test_overallocation(self):
        self.assertEqual(residue_screen(self.fixture|{"feed_reserved_kg":99})["state"],"overallocated")
    def test_unreviewed_and_actual(self):
        self.assertEqual(residue_screen(self.fixture|{"feed_and_soil_priorities_reviewed":False})["state"],"priorities-unreviewed")
        self.assertEqual(residue_screen(self.fixture|{"evidence_class":"field_observation"})["state"],"not-synthetic")
    def test_no_water_or_price(self):
        r=residue_screen(self.fixture);self.assertIsNone(r["actual_water_yield"]);self.assertIsNone(r["current_cost"]);self.assertFalse(r["actual_material_proven"])
if __name__=="__main__":unittest.main()
