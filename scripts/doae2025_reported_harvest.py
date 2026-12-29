"""Dated official farmer-reported ranges; not matched market observations."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-doae2025-reported-harvest-v1.json"
def audit(d):
    q=tuple(map(D,d["reported_bales_per_rai"]));p=tuple(map(D,d["reported_historical_thb_per_bale"]))
    corners=tuple(x*y for x in q for y in p)
    return {"conditional_gross_range":(min(corners),max(corners)),"actual_paid_accepted_known":d["actual_paid"] is not None and d["accepted_mass"] is not None,"actual_market_known":False}
