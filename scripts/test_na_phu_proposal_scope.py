import unittest
from na_phu_proposal_scope import audit
class ProposalTests(unittest.TestCase):
    def args(self):return dict(rights=True,quality=True,paid_cost="5",qualified_volume=35)
    def test_proposal_not_supply(self):
        self.assertIsNone(audit("survey/preparation-for-funding-request",**self.args())["eligible_hypothetical_supply"])
    def test_rights_quality_independent(self):
        for k in ("rights","quality"):
            a=self.args();a[k]=None;self.assertIsNone(audit("hypothetical-commissioned",**a)["eligible_hypothetical_supply"])
    def test_unknown_cost_not_free(self):
        a=self.args();a["paid_cost"]=None;self.assertIsNone(audit("hypothetical-commissioned",**a)["eligible_hypothetical_supply"])
    def test_hypothetical_positive(self):
        x=audit("hypothetical-commissioned",**self.args());self.assertEqual(x["residual_hypothetical_demand"],65);self.assertFalse(x["actual_water_known"])
    def test_excess_no_extra_credit(self):
        a=self.args();a["qualified_volume"]=150;self.assertEqual(audit("hypothetical-commissioned",**a)["eligible_hypothetical_supply"],100)
    def test_no_actual_right(self):self.assertFalse(audit("hypothetical-commissioned",**self.args())["actual_farm_access_known"])
if __name__=="__main__":unittest.main()
