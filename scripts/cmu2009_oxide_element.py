"""Historical reported unit inconsistency; not application advice."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-cmu2009-oxide-element-v1.json"
def audit(d):
    rows={}
    for r in d["rows"]:
        x=D(r["oxide"]);p=x*D(d["p_factor"]);k=x*D(d["k_factor"])
        rows[r["id"]]={"converted_p":p,"converted_k":k,"printed_p_agrees":p.quantize(D(".01"))==D(r["reported_p"]),"printed_k_agrees":k.quantize(D(".01"))==D(r["reported_k"])}
    return {"rows":rows,"actual_market_known":False}
