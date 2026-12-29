from datetime import date
from decimal import Decimal
import unittest
from grower_decision_gate import readiness, material_delta_kg

class TestGrowerGate(unittest.TestCase):
    as_of=date(2026,12,29)
    def expected(self,record):
        return readiness(record,self.as_of,30)
    def test_blank_market(self):
        r=self.expected({})
        self.assertFalse(r["metadata_ready_for_review"])
        self.assertIsNone(r["current_price"])
    def test_historical_not_market(self):
        # DLD R4907 Table 7 p101 initial establishment inputs only; no current quote.
        r=self.expected({"evidence_class":"published_research","source_date":"2006","quantity":150,"price_amount":1,
                         "quantity_unit":"kg","price_unit":"THB/kg","price_currency":"THB"})
        self.assertIn("not-current-source-class",r["reasons"])
        self.assertIn("invalid:source_date",r["reasons"])
        self.assertIsNone(r["current_price"])
    def test_source_rights(self):
        r=self.expected({"evidence_class":"external_market_quote","consent_publication":"unknown"})
        self.assertIn("publication-rights-unconfirmed",r["reasons"])
    def test_missing_quality_and_payment(self):
        r=self.expected({"evidence_class":"external_market_quote","consent_publication":"permitted"})
        self.assertIn("missing:buyer_specification",r["reasons"])
        self.assertIn("missing:payment_term",r["reasons"])
    def test_future_and_bad_date(self):
        r=self.expected({"record_date":"2027-01-01","source_date":"unknown"})
        self.assertIn("out-of-window:record_date",r["reasons"])
        self.assertIn("invalid:source_date",r["reasons"])
    def test_stale_metadata_fixture(self):
        r=self.expected({"source_date":"2026-10-01"}) # artificial date only, no market price
        self.assertIn("out-of-window:source_date",r["reasons"])
    def test_no_unit_conversion_assumed(self):
        r=self.expected({"quantity_unit":"bale","price_currency":"THB","price_unit":"THB/kg"})
        self.assertIn("incompatible-unit",r["reasons"])
    def test_historical_rate_delta(self):
        self.assertEqual(material_delta_kg(1600,150,500),Decimal("350"))
        self.assertEqual(material_delta_kg(400,150,500),Decimal("87.5"))
    def test_invalid_area_or_rates(self):
        for args in ((0,150,500),(400,500,150),(True,150,500),(400,"nan",500)):
            with self.assertRaises(ValueError): material_delta_kg(*args)
    def test_no_implicit_authorization(self):
        r=self.expected({"evidence_class":"external_market_quote","record_date":"2026-12-29"})
        self.assertFalse(r["transaction_authorized"])
        self.assertFalse(r["market_verified"])
if __name__=="__main__":unittest.main()
