from decimal import Decimal as D
import unittest
class RuziConcentrationRetentionTests(unittest.TestCase):
    def test_displayed_mean_as_is_conversion(self):
        c1=(1-D(".748"))*D(".072")
        c3=(1-D(".747"))*D(".073")
        self.assertEqual(c1,D(".018144"))
        self.assertEqual(c3,D(".018469"))
        self.assertGreater(c3,c1)
        self.assertTrue(D(".9824")<c1/c3<D(".9825"))
    def test_hypothetical_mass_loss_reverses_concentration_only_gain(self):
        before=D(".018144")
        after=D(".018469")*D(".98")
        self.assertLess(after,before)
        self.assertIsNone(None) # actual paired retained mass absent
if __name__=="__main__":unittest.main()
