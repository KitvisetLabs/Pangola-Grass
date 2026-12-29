import unittest,json
from jica_cost_scope import audit,DATA
class JICACostTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_gaps(self):self.assertTrue(all(c["gap_equals_fixed_depr"] for c in self.r["cases"].values()))
    def test_irrigated_pangola(self):self.assertEqual(self.r["cases"]["irrigated_pangola"]["arithmetic_sensitivity_net"],3305.83)
    def test_nonirrigated_pangola(self):self.assertEqual(self.r["cases"]["nonirrigated_pangola"]["arithmetic_sensitivity_net"],954.64)
    def test_irrigated_difference(self):self.assertEqual(self.r["irrigated_difference_sensitivity"],693.49)
    def test_nonirrigated_difference(self):self.assertEqual(self.r["nonirrigated_difference_sensitivity"],522.12)
    def test_no_full_cost(self):self.assertFalse(self.r["full_cost_proven"])
if __name__=="__main__":unittest.main(verbosity=2)
