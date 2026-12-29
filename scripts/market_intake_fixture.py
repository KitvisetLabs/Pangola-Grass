"""Synthetic-only market evidence intake gate; never publishes or contacts."""
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Candidate:
    mode:str
    stage:str
    source_status:str
    publication_eligible:bool
    deidentified_review:bool
    already_occurred:bool
    dated:bool
    region_present:bool
    spec_present:bool
    quantity_basis_present:bool
    price_basis_present:bool
    terms_present:bool

def review(c):
    if not isinstance(c,Candidate) or c.mode!="synthetic":return "unsupported"
    if c.stage not in ("inquiry","quote","sale"):return "unsupported-stage"
    if c.source_status!="fixture-source-confirmed" or c.already_occurred is not True:return "insufficient-source"
    if c.publication_eligible is not True or c.deidentified_review is not True:return "withhold"
    if not all(v is True for v in (c.dated,c.region_present,c.spec_present)):return "missing-context"
    if c.stage in ("quote","sale") and not all(v is True for v in (c.quantity_basis_present,c.price_basis_present,c.terms_present)):return "missing-commercial-basis"
    return "fixture-review-candidate-only"
