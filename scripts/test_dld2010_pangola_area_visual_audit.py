import unittest
from decimal import Decimal as D
class DLD2010AreaVisualAuditTests(unittest.TestCase):
    def test_visual_page_sums(self):
        p=tuple(map(D,("7090","5677.5","140.5")));o=tuple(map(D,("5018.75","1148.25","4414")))
        self.assertEqual(sum(p),12908);self.assertEqual(sum(o),10581);self.assertEqual(sum(p)+sum(o),23489)
        self.assertEqual(sum((22,24,6)),52);self.assertNotEqual(52,53)
