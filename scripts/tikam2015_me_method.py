"""Historically distinct estimates; no actual price or feeding advice."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2015-me-method-v1.json"
def audit(d):
    rows={r["id"]:{k:D(r["dm"])*D(r[k]) for k in ("me_vivo","me_vitro")} for r in d["rows"]}
    return {"as_is":rows,"fresh_minus_silage":{k:rows["fresh"][k]-rows["silage"][k] for k in ("me_vivo","me_vitro")},"actual_market_known":False}
