import unittest
from fractions import Fraction as F
class Tlri2011PangolaMachineryEnergyTests(unittest.TestCase):
    def test_historical_stage_totals_and_denominators(self):
        mechanical=F("13.79")*24
        fertilizer=1729+126+199
        self.assertEqual(F("5.28")*24,F("126.72"))
        self.assertEqual(mechanical,F("330.96"))
        self.assertEqual(fertilizer+mechanical,F("2384.96"))
        self.assertEqual(fertilizer+mechanical-2384,F("0.96"))
        self.assertEqual(F("44.6")+F("26.4"),71)
        self.assertEqual(F(1729,2384)*100, F(172900,2384))
        self.assertGreater(F(1729,2384),F("0.725"))
