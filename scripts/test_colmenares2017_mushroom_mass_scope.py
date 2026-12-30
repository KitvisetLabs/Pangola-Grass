import unittest
from decimal import Decimal as D
class Colmenares2017MushroomMassTests(unittest.TestCase):
    def test_mean_ratio_not_measured_substrate(self):
        fresh=D("181.2");be=D("51.7");conditional=fresh*100/be
        self.assertEqual(conditional.quantize(D(".01")),D("350.48"))
        self.assertNotEqual(("fresh mushroom","dry substrate"),("dry mushroom","dry substrate"))
        self.assertGreater(be,D("37.7"));self.assertGreater(D("37.7"),D("18.5"))
