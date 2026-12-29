"""Decision-evidence readiness only: never certify current prices or supplier quality."""
from datetime import date
from decimal import Decimal, InvalidOperation

REQUIRED=("record_date","product_channel","buyer_specification","quantity","quantity_unit",
          "price_amount","price_currency","price_unit","delivery_term","payment_term",
          "source_url_or_reference","source_date","rights_note")
CURRENT_CLASSES={"external_market_quote","field_observation"} # observed sale still must be verified

def quantity(x):
    if isinstance(x,bool):
        raise ValueError("invalid quantity")
    try:d=Decimal(str(x))
    except InvalidOperation:raise ValueError("invalid quantity") from None
    if not d.is_finite() or d<=0:raise ValueError("invalid quantity")
    return d

def readiness(record, as_of, max_age_days):
    """Validate structure and age; not proof that a quote or claim is true."""
    if type(as_of) is not date or type(max_age_days) is not int or max_age_days < 0:
        raise ValueError("explicit as-of date and nonnegative age policy required")
    reasons=[]
    if record.get("evidence_class") not in CURRENT_CLASSES:reasons.append("not-current-source-class")
    if record.get("consent_publication") not in ("permitted","public-source-reviewed"):
        reasons.append("publication-rights-unconfirmed")
    for field in REQUIRED:
        if record.get(field) in (None,""):reasons.append("missing:"+field)
    for field in ("source_date","record_date"):
        raw=record.get(field)
        if raw:
            try:parsed=date.fromisoformat(raw)
            except (TypeError,ValueError):reasons.append("invalid:"+field);continue
            age=(as_of-parsed).days
            if age<0 or age>max_age_days:reasons.append("out-of-window:"+field)
    for field in ("quantity","price_amount"):
        if record.get(field) not in (None,""):
            try:quantity(record[field])
            except ValueError:reasons.append("invalid:"+field)
    if record.get("quantity_unit")!="kg" or record.get("price_unit")!="THB/kg" or record.get("price_currency")!="THB":
        reasons.append("incompatible-unit")
    # Never turn structurally complete metadata into a confirmed quote or sale.
    return {"metadata_ready_for_review":not reasons,"reasons":reasons,
            "market_verified":False,"current_price":None,"transaction_authorized":False}

def material_delta_kg(area_m2, lower_rate, upper_rate):
    area=quantity(area_m2);lo=quantity(lower_rate);hi=quantity(upper_rate)
    if hi<lo:raise ValueError("upper rate below lower")
    return area*(hi-lo)/Decimal(1600)
