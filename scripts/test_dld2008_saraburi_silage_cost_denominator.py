from decimal import Decimal as D,ROUND_HALF_UP
import unittest
class HistoricalCostDenominatorTests(unittest.TestCase):
    def test_conditional_rounding_denominators(self):
        pairs=[("2562.19","20.33"),("2454.82","20.80"),("2513.47","20.60"),("2532.38","20.42"),("2427.14","20.92")]
        options=[[n for n in range(100,141) if (D(total)/D(n)).quantize(D(".01"),rounding=ROUND_HALF_UP)==D(unit)] for total,unit in pairs]
        self.assertEqual(options,[[126],[118],[122],[124],[116]])
        inferred=[x[0] for x in options]
        self.assertEqual(sum(inferred),606)
        self.assertEqual(D(sum(inferred))/5,D("121.2"))
        self.assertEqual(sum(n<=120 for n in inferred),2)
    def test_denominator_not_paid_acceptance(self):
        inferred_count=606;delivered=None;paid=None
        self.assertGreater(inferred_count,0)
        self.assertIsNone(delivered);self.assertIsNone(paid)
if __name__=="__main__":unittest.main()
