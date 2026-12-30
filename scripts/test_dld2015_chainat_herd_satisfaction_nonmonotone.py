import unittest
from decimal import Decimal as D
class ChainatHerdSatisfactionNonmonotone(unittest.TestCase):
    def test_adjacent_group_contrasts(self):
        v=list(map(D,["3.55","3.64","3.31","3.91"]))
        self.assertEqual([b-a for a,b in zip(v,v[1:])],[D(".09"),D("-.33"),D(".60")])
        self.assertFalse(all(b>=a for a,b in zip(v,v[1:])))
        self.assertEqual(max(v)-min(v),D(".60"))
    def test_non_significant_not_equal(self):
        self.assertNotEqual(D("3.56"),D("3.65"))
if __name__=="__main__":unittest.main()
