import unittest
from pg_r14_cpy_joint_scenarios import audit
class JointTests(unittest.TestCase):
    def test_pairing_changes(self):
        a=audit([(0,"1",".7"),(100,1,1)])
        self.assertEqual(a["joint_ranking"],"30");self.assertEqual(a["independent_ranking"],"unresolved")
    def test_unknown(self):self.assertIsNone(audit()["joint_ranking"])
    def test_actual_dependence(self):self.assertFalse(audit([(0,1,1)])["actual_dependence_known"])
    def test_unfavorable(self):self.assertEqual(audit([(0,1,1),(100,".8",1)])["joint_ranking"],"45")
if __name__=="__main__":unittest.main()
