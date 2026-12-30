import unittest
from fractions import Fraction as F
from test_chen2024_pangola_dryer_weighted_fuel import ROWS,totals
MOISTURE=list(map(F,("8.7","10.6","7.2","10.8","10.0","9.7","12.4","8.5","10","6.1","20.3","9.1","8","7.7")))
def dry_proxy(ids):
    return sum(6*F(ROWS[i-1][0])*(1-MOISTURE[i-1]/100) for i in ids)
class Chen2024PangolaDryerDryMassTests(unittest.TestCase):
    def test_conditional_product_of_displayed_means(self):
        all_ids=list(range(1,15));done=[i for i in all_ids if i!=11]
        self.assertEqual(dry_proxy(all_ids),F("21396.0438"))
        self.assertEqual(dry_proxy((11,)),F("1349.9586"))
        self.assertEqual(dry_proxy(done),F("20046.0852"))
        mass,fuel=totals(all_ids)
        self.assertGreater(fuel*1000/dry_proxy(all_ids),fuel*1000/mass)
        self.assertGreater(fuel*1000/dry_proxy(done),52)
        self.assertLess(fuel*1000/dry_proxy(done),F("52.18"))
