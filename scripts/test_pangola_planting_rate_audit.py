"""Deterministic source audit tests; source transcription needs independent reread."""
from copy import deepcopy
from decimal import Decimal
import json
import unittest
from pangola_planting_rate_audit import DATA_PATH, audit, plant_mass_kg

class TestPlantingRateAudit(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA_PATH.read_text())

    def test_selected_discrepancies(self):
        self.assertEqual(audit(self.data)["abstract_minus_selected_rows_kg_rai"],
                         {"y2_dm_kg_rai": 15, "annual_mean_dm_kg_rai": 57})

    def test_historical_cost(self):
        self.assertEqual(audit(self.data)["historical_cost_delta_150_to_500_thb_rai"], 350)

    def test_quantity_scaling(self):
        self.assertEqual(plant_mass_kg(400, 150), Decimal("37.5"))
        self.assertEqual(plant_mass_kg(400, 400), Decimal("100"))
        self.assertEqual(plant_mass_kg(1600, 500), Decimal("500"))

    def test_invalid_quantities(self):
        for invalid in (False, 0, -1, "NaN", "Infinity"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                plant_mass_kg(invalid, 150)

    def test_tampered_historical_cost(self):
        altered = deepcopy(self.data)
        altered["selected_facts"][0]["initial_cost_thb_rai"] += 1
        with self.assertRaises(ValueError):
            audit(altered)

    def test_duplicate_selected_row(self):
        self.data["selected_facts"].append(self.data["selected_facts"][0])
        with self.assertRaises(ValueError):
            audit(self.data)

    def test_reject_observation_contamination(self):
        self.data["market_observations"] = [{"unexpected": True}]
        with self.assertRaises(ValueError):
            audit(self.data)

    def test_no_current_price_in_output(self):
        self.assertIsNone(audit(self.data)["current_price_or_revenue"])

if __name__ == "__main__":
    unittest.main()
