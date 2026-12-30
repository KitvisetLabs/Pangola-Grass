import unittest
from decimal import Decimal as D
class DLD2004CycleAnnualTests(unittest.TestCase):
    def test_unique_conditional_integer_total(self):
        for n,mean,total in [(12,"5.67",68),(33,"4.64",153)]:
            m,e=D(mean),D(".005")
            self.assertEqual([k for k in range(n*8) if m-e<=D(k)/n<m+e],[total])
    def test_five_pairs_and_fresh_residual_adverse(self):
        for n,k,pairs in [(12,68,[("3928.84","693.32"),("8068.75","1423.90"),("4139.91","730.58")]),(33,153,[("4917.19","1060.57"),("9065.36","1955.27"),("4148.17","894.70")])]:
            factor=D(k)/n;e=D(".005")
            for annual,cycle in pairs:
                a,c=map(D,(annual,cycle))
                compatible=(c-e)*factor<=a+e and (c+e)*factor>=a-e
                self.assertEqual(compatible,not (n==12 and annual=="4139.91"))
