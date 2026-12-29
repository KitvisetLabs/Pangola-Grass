import unittest,json
from decimal import Decimal as D
from dld2010_had_asa_gross_ratio import audit,DATA,MARGIN
class GrossRatioTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()),json.loads(MARGIN.read_text()))
    def test_inside_historical_ranges(self):self.assertTrue(all(r["inside_reported_price_range"] for r in self.a["rows"].values()))
    def test_conditional_fraction(self):self.assertTrue(all(D(".99")<r["conditional_min_mass_fraction_at_max_price"]<1 for r in self.a["rows"].values()))
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
