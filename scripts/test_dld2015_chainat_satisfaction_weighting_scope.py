import unittest
from decimal import Decimal as D,ROUND_HALF_UP
class ChainatSatisfactionWeightingScope(unittest.TestCase):
    def test_distinct_aggregate_weighting(self):
        domains=list(map(D,["3.48","3.24","3.77","3.77","3.39","3.90"]))
        items=list(map(D,["3.50","3.40","3.46","3.53","3.53","3.21","3.24","3.25","3.70","3.85","3.94","3.91","3.77","3.46","3.39","3.90"]))
        rnd=lambda x:x.quantize(D(".01"),rounding=ROUND_HALF_UP)
        self.assertEqual(rnd(sum(domains)/len(domains)),D("3.59"))
        self.assertEqual(rnd(sum(items)/len(items)),D("3.57"))
    def test_mean_not_individual_acceptance(self):
        # Synthetic equal mean on ordinal five-point scale, differing high-rating count.
        a=[3,4];b=[2,5]
        self.assertEqual(sum(a),sum(b))
        self.assertNotEqual(sum(x==5 for x in a),sum(x==5 for x in b))
if __name__=="__main__":unittest.main()
