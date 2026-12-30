import unittest
from jica2013_equipment_acceptance_scope import compare
class EquipmentAcceptanceTests(unittest.TestCase):
    def test_provided_refused_and_planned_are_distinct(self):
        x=compare();e=x["reported_events"];self.assertEqual(e["mower"],"provided");self.assertEqual(e["hay_baler"],"refused-transferred");self.assertEqual(e["future_extension"],"planned");self.assertIs(x["all_planned_equipment_accepted"],False)
    def test_no_paid_or_independent_evidence(self):
        x=compare()
        for k in ("actual_farmer_paid_purchase","actual_earned_revenue","actual_independent_operation","cross_report_duplicate_counted"):self.assertIs(x[k],False)
if __name__=="__main__":unittest.main()
