import unittest
from pg_r11_shared_capacity import audit
class SharedCapacityTests(unittest.TestCase):
    def test_minimum_and_range(self):
        vals=[audit(x,60-x)["unmet"] for x in range(61)];self.assertEqual((min(vals),max(vals)),(10,35));self.assertEqual([i for i,v in enumerate(vals) if v==10],list(range(25,36)))
    def test_double_credit(self):
        with self.assertRaises(ValueError):audit(60,60)
    def test_no_supply(self):self.assertEqual(audit(0,0)["unmet"],70)
    def test_proposal_unknown(self):self.assertIsNone(audit(30,30,stage="survey")["unmet"])
    def test_independent_gates(self):
        for k in ["rights","quality","paid_cost_known"]:self.assertIsNone(audit(30,30,**{k:None})["unmet"])
    def test_no_actual_allocation(self):self.assertIsNone(audit(30,30)["actual_allocation"])
if __name__=="__main__":unittest.main()
