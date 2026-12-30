import unittest
from fractions import Fraction as F
def eligible_pangola_result(species,stage,denominator):
    return (species,stage,denominator)==("pangola","lab-BMP","VS-added")
class Chula2011BiomassMethaneScopeTests(unittest.TestCase):
    def test_distinct_species_stage_basis(self):
        self.assertEqual(F("0.140")/F("0.170"),F(14,17))
        self.assertTrue(eligible_pangola_result("pangola","lab-BMP","VS-added"))
        for row in [("purple-guinea","lab-BMP","VS-added"),("pangola","lab-BMP","dry-mass"),("pangola","reactor","VS-added")]:self.assertFalse(eligible_pangola_result(*row))
