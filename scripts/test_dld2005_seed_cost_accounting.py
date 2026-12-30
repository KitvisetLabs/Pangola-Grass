from fractions import Fraction as F
import unittest
class Dld2005SeedCostAccountingTests(unittest.TestCase):
    def test_six_category_closure(self):
        rows=("421.30 326.26 221.99 403.63 1302.47","638.38 452.45 350.47 662.93 945.91","510.84 404.42 370.17 538.18 961.33","522.56 377.38 951.21 341.91 2696.15","713.11 335.89 1141.93 568.82 2549.93","287.98 172.57 100.69 107.93 323.25")
        self.assertEqual([sum(map(F,s.split())) for s in rows],list(map(F,"2675.65 3050.14 2784.94 4889.21 5309.68 992.42".split())))
        self.assertEqual(round(F("1302.47")/F("2675.65")*100,2),F("48.68"))
        self.assertEqual(F("2675.65")-F("421.30"),F("2254.35"))
