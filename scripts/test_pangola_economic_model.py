import json
import unittest
from pathlib import Path
from pangola_economic_model import source_arithmetic, evaluate, comparative_net_threshold

DATA=json.loads((Path(__file__).resolve().parent.parent/"datasets"/"derived"/"pg-task-016-economic-scenarios-v1.json").read_text(encoding="utf-8"))
BASE=DATA["illustrative_routes"][0]
DRY=DATA["illustrative_routes"][2]

class ModelTests(unittest.TestCase):
    def test_historical_arithmetic(self):
        actual=source_arithmetic(DATA["historical_inputs"])
        self.assertEqual(actual,{"gross_thb_rai_year":"64800.00","paddy_gross_equivalence_thb_kg":"92.57","cassava_gross_equivalence_thb_kg":"12.96","cane_gross_equivalence_thb_t":"6480.00","cattle_feed_cost_equivalence_thb_kg":"2.74","paddy_57_reverse_implied_gross_thb_rai":"39900.00","paddy_57_reverse_implied_grass_price_thb_kg":"1.66"})
        self.assertEqual(DATA["historical_inputs"]["paddy_threshold_page3_thb_kg"],"57")
        self.assertEqual(DATA["historical_inputs"]["paddy_threshold_reported_thb_kg"],"92")
    def test_fresh_mass_and_margin(self):
        result=evaluate(BASE)
        self.assertEqual(result["product_sold_kg_rai_year"],"7200.00")
        self.assertEqual(result["dm_sold_kg_rai_year"],"1800.00")
        self.assertEqual(result["modeled_margin_before_unlisted_finance_tax_thb_rai_year"],"3720.00")
        self.assertEqual(result["cost_thb_per_kg_dm_sold"],"7.93")
    def test_dry_mass_and_margin(self):
        result=evaluate(DRY)
        self.assertEqual(result["dm_sold_kg_rai_year"],"1620.00")
        self.assertEqual(result["product_sold_kg_rai_year"],"1905.88")
        self.assertEqual(result["modeled_margin_before_unlisted_finance_tax_thb_rai_year"],"-296.47")
    def test_downside_is_not_guaranteed_profit(self):
        for route in (DATA["illustrative_routes"][1],DATA["illustrative_routes"][3]):
            self.assertTrue(evaluate(route)["modeled_margin_before_unlisted_finance_tax_thb_rai_year"].startswith("-"))
    def test_same_basis_net_threshold(self):
        self.assertEqual(comparative_net_threshold(BASE,DATA["illustrative_alternative"]),"13.70")
        self.assertEqual(comparative_net_threshold(DATA["illustrative_routes"][3],DATA["illustrative_alternative"]),"-3.65")
    def test_invalid_inputs(self):
        invalid=[("fresh_kg_rai_year","0"),("fresh_kg_rai_year","-1"),("fresh_kg_rai_year",8000),("initial_moisture_wb_fraction","1"),("initial_moisture_wb_fraction","NaN"),("saleable_fraction","1.1"),("saleable_fraction","0"),("processing_cost_thb_rai_year","Infinity"),("sale_price_thb_per_kg_product","1e6"),("fresh_kg_rai_year","1000000001"),("evidence_class","measured"),("route","unknown")]
        for key,value in invalid:
            with self.subTest(key=key,value=value), self.assertRaises(ValueError):
                evaluate(dict(BASE,**{key:value}))
        with self.assertRaises(ValueError):
            evaluate(dict(DRY,final_moisture_wb_fraction="0.8"))
        with self.assertRaises(ValueError):
            evaluate(dict(DRY,dm_retention_fraction="0"))
        with self.assertRaises(ValueError):
            comparative_net_threshold(BASE,dict(DATA["illustrative_alternative"],evidence_class="observed"))
    def test_missing_input_does_not_infer(self):
        r=dict(BASE);del r["annual_fixed_cost_thb_rai"]
        with self.assertRaises(KeyError):evaluate(r)

if __name__=="__main__":
    unittest.main(verbosity=2)
