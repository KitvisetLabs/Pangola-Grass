import unittest
from decimal import Decimal as D
from bce2025_project_spend_impact_scope import projection_gross,ratio,matched_paid_margin
class BCEImpactScopeTests(unittest.TestCase):
    def test_reported_conditional_projection(self):
        self.assertEqual(projection_gross(150,3000,2,1),D(900000))
        self.assertEqual(ratio(900000,167520).quantize(D(".01")),D("5.37"))
    def test_synthetic_scale_not_real_sale(self):
        self.assertEqual(projection_gross(5,3000,2,1),D(30000))
        self.assertEqual(projection_gross(10,3000,2,1),D(60000))
        self.assertIsNone(matched_paid_margin(900000,167520,False))
    def test_unknown_paid(self):self.assertIsNone(matched_paid_margin(None,167520,True))
if __name__=="__main__":unittest.main()
