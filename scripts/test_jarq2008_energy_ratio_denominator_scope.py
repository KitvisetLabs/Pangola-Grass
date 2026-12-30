import unittest
from decimal import Decimal as D
from jarq2008_energy_ratio_denominator_scope import compare
class EnergyRatioScopeTests(unittest.TestCase):
    def test_sample_ratio_and_reported_animal_aggregate(self):
        x=compare();self.assertEqual(x["ratio_de_ge_sample"].quantize(D(".001")),D(".537"));self.assertEqual(x["ratio_me_ge_sample"].quantize(D(".001")),D(".417"))
        self.assertLess(x["ratio_de_ge_sample"],x["reported_animal_de_ge"]);self.assertLess(x["ratio_me_ge_sample"],x["reported_animal_me_ge"])
        self.assertEqual(x["ratio_me_de_sample"].quantize(D(".001")),x["reported_animal_me_de"])
    def test_no_corrected_or_paid_basis(self):
        x=compare()
        for k in ("same_aggregate_denominator_verified","actual_accepted_energy_verified","feeding_recommendation"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
