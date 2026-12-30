from fractions import Fraction as F
import unittest
class Balbuena1970ObservationWindowTests(unittest.TestCase):
    def test_aggregate_window_not_experiment(self):
        # Selected source aggregate sums and number of listed intervals.
        a,b=232,221
        self.assertEqual(F(a,4)-F(b,5),F("13.8"))
        self.assertEqual(round(F(a,4)-F(b,5)),14)
        self.assertEqual((250-a,250-b),(18,29))
