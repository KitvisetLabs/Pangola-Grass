import unittest
from fractions import Fraction as F
from test_chen2024_pangola_dryer_dry_mass import dry_proxy
INITIAL_W=list(map(F,("413.3","324.7","488.8","441.4","462.2","375.5","308.5","393.4","313.5","349.1","321.5","350","320.5","343.8")))
INITIAL_M=list(map(F,("37","18.9","61","35.6","35","21.5","25.4","32.1","26.2","34.5","30.2","23.9","22.3","16")))
def initial_proxy(ids):
    return sum(6*INITIAL_W[i-1]*(1-INITIAL_M[i-1]/100) for i in ids)
class Chen2024PangolaDryerDryMassChangeTests(unittest.TestCase):
    def test_conditional_mean_products_do_not_establish_dry_loss(self):
        ids=list(range(1,15))
        self.assertEqual(initial_proxy(ids),F("21477.9744"))
        self.assertEqual(dry_proxy(ids)-initial_proxy(ids),F("-81.9306"))
        positive=[i for i in ids if dry_proxy((i,))>initial_proxy((i,))]
        self.assertEqual(positive,[2,7,8,9,10,11,14])
        self.assertEqual(dry_proxy((13,))-initial_proxy((13,)),F("-81.051"))
