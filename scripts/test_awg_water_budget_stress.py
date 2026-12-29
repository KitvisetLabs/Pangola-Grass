import unittest,json
from copy import deepcopy
from decimal import Decimal as D
from awg_water_budget_stress import stress,DATA
class AuditTests(unittest.TestCase):
    def setUp(self):self.d=json.loads(DATA.read_text())
    def test_baseline_margin(self):
        a=stress(self.d,supplement_fraction=.1,retain_margin_fraction=.5);self.assertEqual([D(x["historic_margin"]) for x in a],[540,7260])
    def test_paid_cost_allowance(self):
        a=stress(self.d,supplement_fraction=.1,retain_margin_fraction=.5);self.assertEqual([D(x["paid_extra_cost_allowance"]) for x in a],[270,3630])
    def test_supplement(self):
        a=stress(self.d,supplement_fraction=.1,retain_margin_fraction=.5);self.assertEqual([D(x) for x in a[0]["hypothetical_volume_l"]],[100000,120000])
        self.assertEqual([D(x) for x in a[1]["hypothetical_volume_l"]],[150000,180000])
    def test_full_retention(self):self.assertEqual(D(stress(self.d,supplement_fraction=.1,retain_margin_fraction=1)[0]["paid_extra_cost_allowance"]),0)
    def test_zero_volume(self):
        with self.assertRaises(ValueError):stress(self.d,supplement_fraction=0,retain_margin_fraction=.5)
    def test_no_local(self):
        d=deepcopy(self.d);d["actual_metered"]=1
        with self.assertRaises(ValueError):stress(d,supplement_fraction=.1,retain_margin_fraction=.5)
    def test_no_tariff(self):self.assertTrue(stress(self.d,supplement_fraction=.1,retain_margin_fraction=.5)[0]["not_tariff"])
