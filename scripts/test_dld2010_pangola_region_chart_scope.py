import unittest
from decimal import Decimal as D
class DLD2010RegionChartScopeTests(unittest.TestCase):
    def test_rendered_chart_totals(self):
        pangola=tuple(map(D,("6208","70","248","587.5","1048","3181","1392","33","140.5")))
        other=tuple(map(D,("1258","10","2699.75","1381.25","252","5","68","493","4414")))
        self.assertEqual(sum(pangola),12908);self.assertEqual(sum(other),10581)
        n=pangola[0]+pangola[5]
        self.assertEqual((n*100/sum(pangola)).quantize(D(".01")),D("72.74"))
        self.assertEqual((n*100/(sum(pangola)+sum(other))).quantize(D(".01")),D("39.97"))
