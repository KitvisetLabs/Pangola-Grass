import unittest
from decimal import Decimal as D
class DLD2010AreaAppendixScopeTests(unittest.TestCase):
    def test_visible_rows_and_sum(self):
        # selected derived page totals computed from the source appendix, not farm records
        counts=(22,24,6);self.assertEqual(sum(counts),52);self.assertNotEqual(sum(counts),53)
        self.assertEqual(sum(map(D,("7090","5677.5","140.5"))),D("12908"))
        self.assertEqual(D("12908")+D("10581"),D("23489"))
    def test_named_six_concentration(self):
        area=sum([2266,1134,913,883,827,805]);self.assertEqual(area,6828)
        self.assertEqual((D(area)*100/D(12908)).quantize(D(".01")),D("52.90"))
