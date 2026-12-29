import unittest
from dataclasses import replace
from market_intake_fixture import Candidate,review
class MarketGateTests(unittest.TestCase):
    def setUp(self):self.c=Candidate("synthetic","sale","fixture-source-confirmed",True,True,True,True,True,True,True,True,True)
    def test_baseline(self):self.assertEqual(review(self.c),"fixture-review-candidate-only")
    def test_no_actual(self):self.assertEqual(review(replace(self.c,mode="live")),"unsupported")
    def test_rights(self):
        for k in ("publication_eligible","deidentified_review"):self.assertEqual(review(replace(self.c,**{k:False})),"withhold")
    def test_source(self):
        self.assertEqual(review(replace(self.c,already_occurred=False)),"insufficient-source");self.assertEqual(review(replace(self.c,source_status="unconfirmed")),"insufficient-source")
    def test_context(self):
        for k in ("dated","region_present","spec_present"):self.assertEqual(review(replace(self.c,**{k:False})),"missing-context")
    def test_quote_sale_basis(self):
        for stage in ("quote","sale"):
            for k in ("quantity_basis_present","price_basis_present","terms_present"):self.assertEqual(review(replace(self.c,stage=stage,**{k:False})),"missing-commercial-basis")
    def test_inquiry_distinct(self):
        self.assertEqual(review(replace(self.c,stage="inquiry",price_basis_present=False,quantity_basis_present=False,terms_present=False)),"fixture-review-candidate-only")
        self.assertEqual(review(replace(self.c,stage="listing")),"unsupported-stage")
