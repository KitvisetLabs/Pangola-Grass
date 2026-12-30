import unittest
from decimal import Decimal as D,ROUND_HALF_UP
class MombasaProteinYieldAggregation(unittest.TestCase):
    def test_matched_plot_protein_products(self):
        dm=list(map(D,["4974","5043","4962","4890"]))
        cp=list(map(D,["13.0","13.4","12.7","13.2"]))
        products=[a*b/100 for a,b in zip(dm,cp)]
        self.assertEqual([x.quantize(D("1"),rounding=ROUND_HALF_UP) for x in products],list(map(D,["647","676","630","645"])))
        self.assertEqual(sum(products)/4,D("649.509"))
    def test_aggregate_different_estimators(self):
        self.assertEqual(D("4985")*D(".13"),D("648.05"))
        self.assertEqual(D(647+676+630+645)/4,D("649.5"))
        self.assertEqual(D("649.5").quantize(D("1"),rounding=ROUND_HALF_UP),D("650"))
if __name__=="__main__":unittest.main()
