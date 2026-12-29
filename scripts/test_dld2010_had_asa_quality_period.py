import unittest,json
from decimal import Decimal as D
from dld2010_had_asa_quality_period import audit,DATA,MARGIN
class QualityPeriodTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()),json.loads(MARGIN.read_text()))
    def test_quality_vs_economics(self):
        self.assertEqual((self.a["rows"]["had"]["quality_yield_change"],self.a["rows"]["had"]["economics_yield_change"]),(D("88.4"),D("67.2")))
        self.assertEqual((self.a["rows"]["pg11"]["quality_yield_change"],self.a["rows"]["pg11"]["economics_yield_change"]),(D("-59.8"),D("-77.7")))
    def test_cp_signs(self):self.assertTrue(self.a["rows"]["had"]["quality_product_cp_change"]>0>self.a["rows"]["pg11"]["quality_product_cp_change"])
    def test_no_matched(self):self.assertFalse(self.a["matched_quality_economics_known"]);self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
