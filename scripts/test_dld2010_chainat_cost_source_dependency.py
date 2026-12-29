import unittest
from decimal import Decimal as D
from dld2010_chainat_cost_source_dependency import establishment_total,unique_evidence_groups,produced_cash_per_kg
class ChainatDependencyTests(unittest.TestCase):
    def test_establishment_closes(self):self.assertEqual(establishment_total([660,500,350]),D(1510))
    def test_two_manuals_not_two_independent_samples(self):
        self.assertEqual(unique_evidence_groups(["chainat-2010","chainat-2010"]),1)
        self.assertIsNone(unique_evidence_groups(["chainat-2010",None]))
    def test_produced_cash_only(self):
        self.assertEqual(produced_cash_per_kg(6055,1900),D(6055)/D(1900))
        self.assertIsNone(produced_cash_per_kg(6055,None))
if __name__=="__main__":unittest.main()
