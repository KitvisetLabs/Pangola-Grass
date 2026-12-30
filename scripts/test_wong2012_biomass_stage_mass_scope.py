import unittest
from decimal import Decimal as D
class Wong2012BiomassStageMassTests(unittest.TestCase):
    def test_component_and_annualized_arithmetic(self):
        self.assertEqual(D("33.07")+D("35.46"),D("68.53"))
        self.assertEqual((D("521.03")*100/D("685.30")).quantize(D(".01")),D("76.03"))
        derived=D("37.5")*D(".52103");self.assertEqual(derived,D("19.538625"));self.assertEqual(derived.quantize(D(".01")),D("19.54"))
    def test_scope_not_paired_balance(self):
        self.assertNotEqual(("reducing-sugar","mg/g substrate","separate assay"),("ethanol","g/g substrate","separate assay"))
