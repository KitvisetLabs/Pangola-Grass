import unittest
from fractions import Fraction as F
class SAO2018ForageProgramScope(unittest.TestCase):
    def test_reported_area_partition(self):
        self.assertEqual(9697*5+1901*5,57990)
        self.assertEqual(F(57990,120000)*100,F(1933,40))
    def test_audit_observation_scope(self):
        self.assertEqual(13+20+79,112)
        self.assertEqual(6+56,62)
        self.assertEqual(F(62,79),F(62,79))
        self.assertNotEqual(F(62,79),F(62,112))
if __name__=="__main__":unittest.main()
