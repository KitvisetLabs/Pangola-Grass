"""Historical four-harvest yield/input ratios, no application guidance."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-cmu2009-nutrient-efficiency-v1.json"
def audit(d):
    rows={}
    for r in d["rows"]:
        ry,sy,rt,st,rn=(D(r[k]) for k in ("R_y","ST_y","R_total","ST_total","R_n"))
        rows[r["site"]]={"yield_difference":ry-sy,"total_label_efficiency_factor":(sy/st)/(ry/rt),"n_only_efficiency_factor":(sy/st)/(ry/rn)}
    return {"rows":rows,"actual_market_known":False}
