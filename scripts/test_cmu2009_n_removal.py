import unittest,json
from decimal import Decimal as D
from cmu2009_n_removal import audit,DATA
class RemovalTests(unittest.TestCase):
    def setUp(self):self.a=audit(json.loads(DATA.read_text()))
    def test_chaiprakarn(self):self.assertEqual(self.a["applied_minus_harvest_n"]["Chaiprakarn"],{"R":D(".84"),"ST":D("-2.02")})
    def test_sankamphaeng(self):self.assertEqual(self.a["applied_minus_harvest_n"]["Sankamphaeng"],{"R":D("7.60"),"ST":D("3.74")})
    def test_unknown_balance(self):self.assertFalse(self.a["full_balance_known"]);self.assertFalse(self.a["actual_market_known"])
if __name__=="__main__":unittest.main()
