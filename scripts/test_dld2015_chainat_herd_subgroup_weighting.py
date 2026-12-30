import unittest
from decimal import Decimal as D,ROUND_HALF_UP
class ChainatHerdSubgroupWeighting(unittest.TestCase):
    def test_conditional_subgroup_weights_nonidentified(self):
        means=list(map(D,["3.55","3.64","3.31","3.91"]))
        caps=[225,56,10,7]
        round2=lambda x:x.quantize(D(".01"),rounding=ROUND_HALF_UP)
        solutions=[]
        for b in range(1,57):
            for c in range(1,11):
                for d in range(1,8):
                    a=173-b-c-d
                    weights=[a,b,c,d]
                    if all(0<x<=y for x,y in zip(weights,caps)) and round2(sum(x*y for x,y in zip(weights,means))/173)==D("3.59"):solutions.append(weights)
        self.assertEqual(len(solutions),90)
        self.assertIn([123,42,1,7],solutions);self.assertIn([104,56,6,7],solutions)
    def test_full_population_caps_not_subset_sizes(self):
        self.assertEqual(sum([225,56,10,7,2]),300)
        self.assertEqual(sum([225,56,10,7]),298)
if __name__=="__main__":unittest.main()
