import unittest
from paired_plot_contrast import compare,dm_kg_rai
class PairTests(unittest.TestCase):
    def setUp(self):
        # Artificial values only; not local results.
        self.a=dict(block_id="fixture-block",period_id="fixture-period",management_protocol_id="fixture-management",cultivar="fixture-cultivar",
             soil_group="fixture-soil",water_boundary="field_inlet",plot_id="fixture-A",treatment="control",area_m2=400,
             fresh_kg=100,moisture_pct=75,inlet_l=0,evidence_class="synthetic")
        self.b=self.a|dict(plot_id="fixture-B",treatment="supplement",fresh_kg=120,inlet_l=400)
    def test_normalize(self):
        self.assertEqual(dm_kg_rai(self.a),100)
        c=compare(self.a,self.b)
        self.assertEqual(c["dm_difference_kg_rai"],"20.00")
        self.assertEqual(c["inlet_difference_l_rai"],"1600")
    def test_missing_water(self):
        r=compare(self.a,self.b|{"inlet_l":None})
        self.assertEqual(r["state"],"descriptive-dm-only");self.assertIsNone(r["inlet_difference_l_rai"])
    def test_unmatched_management(self):
        self.assertEqual(compare(self.a,self.b|{"management_protocol_id":"changed"})["state"],"unmatched")
    def test_duplicate_plot(self):
        self.assertEqual(compare(self.a,self.b|{"plot_id":"fixture-A"})["state"],"unmatched")
    def test_permission_and_mixed(self):
        self.assertEqual(compare(self.a,self.b|{"evidence_class":"field_observation"})["state"],"permission-or-class")
        self.assertEqual(compare(self.a,self.b|{"evidence_class":"field_observation","public_release_permission":"permitted"})["state"],"mixed-evidence")
    def test_no_causality_or_price(self):
        r=compare(self.a,self.b)
        self.assertIsNone(r["marginal_water_productivity_kg_l"]);self.assertIsNone(r["current_market_price"])
        self.assertFalse(r["causal_effect_verified"]);self.assertFalse(r["field_measurement_verified"])
    def test_invalid_moisture(self):
        self.assertEqual(compare(self.a,self.b|{"moisture_pct":101})["state"],"invalid-dm-input")
if __name__=="__main__":unittest.main()
