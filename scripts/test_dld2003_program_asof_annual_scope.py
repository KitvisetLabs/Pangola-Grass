import unittest
class DLD2003AsOfAnnualScopeTests(unittest.TestCase):
    def test_distinct_reported_values(self):
        asof=(14017,4690428+1027714,2751974+2129876)
        annual=(21580,48464628,109693879)
        self.assertEqual(tuple(a-b for a,b in zip(annual,asof)),(7563,42746486,104812029))
        scope_a=("as-of-2003-10-01","fresh-plus-hay raw","unpublished source quotation")
        scope_b=("2003 annual series","output unspecified","2010 compilation")
        self.assertNotEqual(scope_a,scope_b)
