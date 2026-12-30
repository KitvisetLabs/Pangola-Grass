import unittest
from decimal import Decimal as D
class DLD2004CommercialPriceConflictTests(unittest.TestCase):
    def test_two_reported_means_preserved(self):
        q=D("4094.70");abstract=D("2.23");table=D("2.24")
        self.assertNotEqual(abstract,table)
        self.assertEqual(q*abstract,D("9131.181"))
        self.assertEqual(q*table,D("9172.128"))
        self.assertEqual(q*(table-abstract),D("40.947"))
