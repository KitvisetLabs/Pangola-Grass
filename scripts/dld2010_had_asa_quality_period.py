"""Historical distinct quality and economics summary periods."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-had-asa-quality-v1.json"
MARGIN=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-had-asa-margin-v1.json"
def audit(d,m):
    q={r["id"]:r for r in d["rows"]};e={r["id"]:r for r in m["rows"]}
    rows={}
    for k in ("had","pg11"):
        a,b=k+"_usual",k+"_trial"
        rows[k]={"quality_yield_change":D(q[b]["yield"])-D(q[a]["yield"]),"economics_yield_change":D(e[b]["yield"])-D(e[a]["yield"]),"cp_point_change":D(q[b]["cp"])-D(q[a]["cp"]),"quality_product_cp_change":(D(q[b]["yield"])*D(q[b]["cp"])-D(q[a]["yield"])*D(q[a]["cp"]))/100}
    return {"rows":rows,"matched_quality_economics_known":False,"actual_market_known":False}
