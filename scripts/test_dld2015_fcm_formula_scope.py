import unittest
from decimal import Decimal as D
def fcm(m,f):return D(m)*(D(".4")+D(15)*D(f)/100)
class DLD2015FCMTests(unittest.TestCase):
    def test_group_mean_products_not_printed_group_mean(self):
        calc=[fcm(m,f).quantize(D(".01")) for m,f in (("11.86","3.45"),("12.05","3.41"),("11.15","3.27"))]
        self.assertEqual(calc,[D("10.88"),D("10.98"),D("9.93")])
        self.assertTrue(all(x!=D(y) for x,y in zip(calc,("10.77","10.65","9.84"))))
    def test_product_of_means_not_mean_of_products(self):
        paired=(fcm("10","4")+fcm("14","3"))/2
        reversed_pair=(fcm("10","3")+fcm("14","4"))/2
        self.assertEqual(fcm("12","3.5"),D("11.1"))
        self.assertNotEqual(paired,reversed_pair)
if __name__=="__main__":unittest.main()
