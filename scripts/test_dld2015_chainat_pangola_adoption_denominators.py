import unittest
from fractions import Fraction as F
class ChainatPangolaAdoption(unittest.TestCase):
    def test_nested_denominators(self):
        self.assertEqual(round(float(F(87,173)*100),1),50.3)
        self.assertEqual(F(87,300)*100,29)
        self.assertEqual(F(173,300)*F(87,173),F(87,300))
    def test_training_overlap_not_identified(self):
        n=300;t=145;g=173
        self.assertEqual((max(0,t+g-n),min(t,g)),(18,145))
        self.assertEqual((max(0,t+87-n),min(t,87)),(0,87))
if __name__=="__main__":unittest.main()
