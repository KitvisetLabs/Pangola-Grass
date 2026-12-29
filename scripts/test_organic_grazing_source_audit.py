import unittest,json
from organic_grazing_source_audit import DATA,audit
class GrazingTests(unittest.TestCase):
    def setUp(self):self.data=json.loads(DATA.read_text())
    def test_abstract_discrepancy(self):
        r=audit(self.data);self.assertEqual(r["t2_table_minus_en_abstract_kg_dm_rai"],"730.00");self.assertTrue(r["thai_abstract_matches_table"])
    def test_scope_and_p(self):
        r=audit(self.data);self.assertTrue(r["t3_abstract_matches_average_not_year3"]);self.assertTrue(r["printed_year3_p_below_005"]);self.assertFalse(r["printed_average_p_below_005"])
    def test_descriptive_difference(self):
        self.assertEqual(audit(self.data)["table_t1_minus_t3_kg_dm_rai"],"676.89")
    def test_no_current_claim(self):
        r=audit(self.data);self.assertIsNone(r["current_grazing_recommendation"]);self.assertIsNone(r["current_price"]);self.assertFalse(r["soil_carbon_credit_verified"])
    def test_invalid(self):
        self.data["selected"]["t2_dm_table"]="NaN"
        with self.assertRaises(ValueError):audit(self.data)
    def test_no_invented_observation(self):
        self.data["current_field_observations"].append({"unknown":True})
        with self.assertRaises(ValueError):audit(self.data)
if __name__=="__main__":unittest.main()
