import unittest
class Isuwan2016PangolaDMPeriodScope(unittest.TestCase):
    def test_first_plus_four_regrowth_period(self):
        first=[368,414,500,584,590];regrowth=[155,237,260,263,393]
        total=[987,1363,1540,1637,2162]
        observed=[a+4*b for a,b in zip(first,regrowth)]
        self.assertEqual(observed,[988,1362,1540,1636,2162])
        self.assertEqual([x-y for x,y in zip(observed,total)],[1,-1,0,-1,0])
    def test_rounding_envelope(self):
        # Two displayed integer means plus four-fold multiplier; no exact correction.
        bound=0.5+4*0.5+0.5
        self.assertEqual(bound,3)
        self.assertLessEqual(1,bound)
if __name__=="__main__":unittest.main()
