import unittest
class PangolaSalesChannelPaymentTests(unittest.TestCase):
    def test_synthetic_gross_vs_collected_net_reversal(self):
        direct_gross=100;intermediary_gross=90
        direct_net=70-15;intermediary_net=90-5
        self.assertGreater(direct_gross,intermediary_gross)
        self.assertLess(direct_net,intermediary_net)
    def test_unpaid_or_unobserved_dividend_not_receipt(self):
        cooperative_receipt=80;service_cost=6;hypothetical_dividend=10;actual_dividend=0
        self.assertEqual(cooperative_receipt-service_cost+actual_dividend,74)
        self.assertNotEqual(cooperative_receipt-service_cost+actual_dividend,cooperative_receipt-service_cost+hypothetical_dividend)
if __name__=="__main__":unittest.main()
