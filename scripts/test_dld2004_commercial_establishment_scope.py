import unittest
from decimal import Decimal as D
def full_residual(gross,listed,extra):
    if extra is None:return None
    if type(extra) is not D or not extra.is_finite() or extra<0:return None
    return gross-listed-extra
class DLD2004EstablishmentScopeTests(unittest.TestCase):
    def test_unknown_is_not_free(self):
        for gross,listed,reported in [("8068.75","3928.84","4139.91"),("9065.36","4917.19","4148.17")]:
            gross,listed,reported=map(D,(gross,listed,reported))
            self.assertIsNone(full_residual(gross,listed,None))
            self.assertEqual(full_residual(gross,listed,D(0)),reported)
            self.assertEqual(full_residual(gross,listed,reported),0)
            self.assertLess(full_residual(gross,listed,reported+D(1)),0)
            self.assertIsNone(full_residual(gross,listed,D(-1)))
