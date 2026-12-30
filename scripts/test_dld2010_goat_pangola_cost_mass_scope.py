import unittest
from decimal import Decimal as D
from dld2010_goat_pangola_cost_mass_scope import compare
class PangolaMassScopeTests(unittest.TestCase):
    def test_two_distinct_derived_denominators(self):
        x=compare();self.assertEqual(x["conditional_dm_mass"],(D("11.925"),D("11.862"),D("11.16")))
        self.assertEqual(x["conditional_accounting_mass"],(D("11.52"),D("11.872"),D("9.36")))
        self.assertEqual(x["difference_accounting_minus_dm"],(D("-.405"),D(".010"),D("-1.80")))
    def test_no_matched_paid_lot_or_corrected_source(self):
        x=compare()
        for k in ("price_basis_verified","actual_paid_supplier_lot","corrected_intake_verified"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
