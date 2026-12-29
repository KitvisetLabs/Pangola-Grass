"""Historical partial N accounting, not soil prescription or measured loss."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-cmu2009-n-removal-v1.json"
def audit(d):
    rows={}
    for r in d["rows"]:
        rows[r["site"]]={k:D(r[k+"_apply"])-4*D(r[k+"_remove_cut"]) for k in ("R","ST")}
    return {"applied_minus_harvest_n":rows,"full_balance_known":False,"actual_market_known":False}
