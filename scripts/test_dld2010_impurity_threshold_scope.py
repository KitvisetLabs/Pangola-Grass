import unittest
from decimal import Decimal as D
def literal_candidates(p):
    return tuple(label for label,ok in (("lt5",p<5),("lt10",p<10),("lt15",p<15),("gt15",p>15)) if ok)
class DLD2010ImpurityThresholdTests(unittest.TestCase):
    def test_overlap_exact_gap_and_unique(self):
        self.assertEqual(literal_candidates(D(4)),("lt5","lt10","lt15"))
        self.assertEqual(literal_candidates(D(5)),("lt10","lt15"))
        self.assertEqual(literal_candidates(D(10)),("lt15",))
        self.assertEqual(literal_candidates(D(15)),())
        self.assertEqual(literal_candidates(D(16)),("gt15",))
