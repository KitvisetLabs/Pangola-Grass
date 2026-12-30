from decimal import Decimal as D
import unittest
class PangolaHistoricalFreightDenominatorTests(unittest.TestCase):
    def test_normalized_20_percent_denominator_variants(self):
        goods=D("100");fraction=D(".20")
        freight_if_base=goods*fraction
        freight_if_delivered=goods/(1-fraction)-goods
        self.assertEqual((freight_if_base,freight_if_delivered),(D("20"),D("25")))
        self.assertEqual((goods+freight_if_base,goods+freight_if_delivered),(D("120"),D("125")))
    def test_same_hypothetical_share_not_actual_cost(self):
        self.assertEqual(D("25")/D("125"),D(".20"))
        self.assertNotEqual(D("20")/D("120"),D(".20"))
        self.assertIsNone(None) # actual vehicle/load/freight invoice absent
if __name__=="__main__":unittest.main()
