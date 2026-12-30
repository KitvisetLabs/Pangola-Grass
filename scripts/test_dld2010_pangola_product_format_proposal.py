from decimal import Decimal as D
import unittest
class PangolaProductFormatProposalTests(unittest.TestCase):
    def test_synthetic_processing_transport_tradeoff_accepted_denominator(self):
        baseline=D("100")+D("20")
        new_cost=D("100")+D("6")+D("10")
        self.assertLess(new_cost,baseline)
        self.assertGreater(new_cost/D(".95"),baseline)
        self.assertTrue(D(".9666")<new_cost/baseline<D(".9667"))
    def test_missing_actual_industrial_evidence(self):
        actual_conversion=None;actual_accepted=None;actual_paid=None
        self.assertIsNone(actual_conversion);self.assertIsNone(actual_accepted);self.assertIsNone(actual_paid)
if __name__=="__main__":unittest.main()
