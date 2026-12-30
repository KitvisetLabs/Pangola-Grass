import unittest
from fractions import Fraction as F
class Taiwan2007PangolaDistrictRoundingTests(unittest.TestCase):
    def test_edition_overlap_and_conditional_area_rounding(self):
        first=[(3746,75670,283427),(3778,79187,299134),(3441,69045,237603)]
        later=[(3746,75670,283427),(3778,79187,299134),(3441,69045,237603)]
        self.assertEqual(first,later)
        districts=[(7,490),(465,38491),(22,1592),(236,10424),(203,26091),(454,45595),(1,90),(1,122),(27,712),(103,11083),(10,711),(897,34652),(384,32826),(58,5800),(448,14101),(89,12010),(19,1850),(17,963)]
        self.assertEqual(tuple(map(sum,zip(*districts))),(3441,237603))
        for area,yield_kg,tons in ((1,150000,90),(1,82074,122)):
            implied=F(tons*1000,yield_kg)
            self.assertGreaterEqual(implied,F(area)-F("0.5"))
            self.assertLess(implied,F(area)+F("0.5"))
        self.assertEqual(F(90*1000,150000),F("0.6"))
