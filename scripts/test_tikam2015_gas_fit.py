import unittest,json
from decimal import Decimal as D
from tikam2015_gas_fit import audit,DATA
class GasFitTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_observed_above_fitted(self):self.assertEqual(self.a["observed_minus_fit"],{"napier":D(".3"),"fresh":D("1.0"),"hay":D(".4"),"silage":D("1.2")})
    def test_negative_fit_lag(self):self.assertEqual(self.a["negative_lags"],["fresh","silage"])
    def test_no_actual(self):self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
