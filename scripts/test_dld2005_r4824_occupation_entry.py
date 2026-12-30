import unittest
from test_dld2005_r4824_before_after_denominator import possible
class Dld2005R4824OccupationEntryTests(unittest.TestCase):
    def test_denominators_are_not_interchangeable(self):
        self.assertEqual(possible(("87.5","4.2","5","3.3")),[120])
        self.assertEqual(possible(("3.4","4.2","1.7","84.9","5.9")),[119])
        self.assertEqual(possible(("32.8","67.2")),[58,61,64,67,116,119])
        self.assertEqual(set(possible(("87.5","4.2","5","3.3")))&set(possible(("32.8","67.2"))),set())
