import unittest
from decimal import Decimal as D
class DLD2010PhysicalScaleTests(unittest.TestCase):
    def test_category_changes_ceiling(self):
        base=sum((20,20,20,10,10,10,5));self.assertEqual(base,95)
        self.assertEqual(tuple(D(base)+s for s in (D(0),D("2.5"),D(5))),(D(95),D("97.5"),D(100)))
        self.assertEqual(D(100)-D(95),D(5))
