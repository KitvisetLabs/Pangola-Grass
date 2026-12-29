"""Historical yield ratio threshold with symbolic paid/accepted variables only."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-cmu2009-nutrient-efficiency-v1.json"
def audit(d):
    return {"rows":{r["site"]:{"r_to_st_paid_cost_limit_equal_acceptance":D(r["R_y"])/D(r["ST_y"]),"st_to_r_acceptance_factor_equal_paid_cost":D(r["ST_y"])/D(r["R_y"])} for r in d["rows"]},"actual_market_known":False}
def r_lower_cost_per_accepted(ry,sy,rc,sc,rq,sq):
    vals=tuple(D(x) for x in (ry,sy,rc,sc,rq,sq))
    if not all(v.is_finite() and v>0 for v in vals) or any(v>1 for v in vals[-2:]):raise ValueError("invalid positive mass/cost/acceptance")
    ry,sy,rc,sc,rq,sq=vals
    left,right=rc*sy*sq,sc*ry*rq
    return "R" if left<right else "ST" if left>right else "tie"
