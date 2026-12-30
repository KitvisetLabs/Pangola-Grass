import unittest
from decimal import Decimal as D
from dld2006_calf_intake_duration import per_day,duration_total,component_ratio
class CalfDurationScopeTests(unittest.TestCase):
    def test_aggregate_fcr_closes(self):
        self.assertEqual(component_ratio(300.37,76).quantize(D(".01")),D("3.95"))
    def test_daily_aggregate_not_duration_total(self):
        self.assertEqual(duration_total(2.725,150),D("408.750"))
        self.assertEqual(per_day(300.37,150).quantize(D(".001")),D("2.002"))
    def test_unknown_paid_scope(self):
        self.assertIsNone(per_day(None,150))
if __name__=="__main__":unittest.main()
