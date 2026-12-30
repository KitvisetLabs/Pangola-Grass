from fractions import Fraction as F
import unittest
class Dld2005R4824ServiceEventScopeTests(unittest.TestCase):
    def test_conditional_count_not_people(self):
        for value,expected in zip((".29","7.19","2.05"),(35,863,246)):
            self.assertEqual([n for n in range(1000) if round(F(n,120),2)==F(value)],[expected])
        self.assertEqual([n for n in range(121) if round(F(n,120)*100,1)==29],[])
        self.assertEqual(round(F(35,120)*100,1),F("29.2"))
