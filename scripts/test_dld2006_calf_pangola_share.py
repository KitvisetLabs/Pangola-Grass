import unittest
from fractions import Fraction
from dld2006_calf_pangola_share import compare
class ShareScopeTests(unittest.TestCase):
    def test_historical_share(self):
        x=compare();self.assertEqual(x["early_share"],Fraction(67,151));self.assertEqual(x["late_share"],Fraction(643,2889));self.assertLess(x["share_change"],0)
    def test_quantity_increases_while_share_decreases(self):
        x=compare();self.assertEqual(x["pangola_quantity_change"],576);self.assertEqual(x["all_hay_quantity_change"],2738)
    def test_no_commercial_claim(self):
        x=compare();self.assertIs(x["first_row_stage_start_ambiguous"],True);self.assertIs(x["paid_accepted_lot"],False);self.assertIs(x["species_cost_attributable"],False)
if __name__=="__main__":unittest.main()
