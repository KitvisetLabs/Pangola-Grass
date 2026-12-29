"""Historical total label vs elemental nutrient denominator; not fertilizer advice."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-cmu2009-nutrient-efficiency-v1.json"
FACTORS=Path(__file__).resolve().parents[1]/"datasets/derived/pg-cmu2009-oxide-element-v1.json"
def audit(d,conv):
    element_p=D("15.0")*D(conv["p_factor"]);element_k=D("15.0")*D(conv["k_factor"])
    rows={}
    for r in d["rows"]:
        ry,sy,rt,st,rn=(D(r[k]) for k in ("R_y","ST_y","R_total","ST_total","R_n"))
        elem=rn+element_p+element_k
        rows[r["site"]]={"r_element_total":elem,"label_ratio":(sy/st)/(ry/rt),"element_ratio":(sy/st)/(ry/elem),"n_only_ratio":(sy/st)/(ry/rn)}
    return {"rows":rows,"actual_market_known":False}
