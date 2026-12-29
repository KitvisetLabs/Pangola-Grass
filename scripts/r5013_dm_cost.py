"""Historical as-is versus dry-mass conditional cost, not prices or feed guidance."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r5013-dm-cost-v1.json"
def audit(d,*,as_is_assumption):
    if as_is_assumption is not True:return {"state":"unit-basis-unresolved","actual_market_known":False}
    out={}
    for x in d["cases"]:
        if not 0<x["dm"]<=1 or not 0<x["cp"]<=1 or x["unit"]<=0:raise ValueError("invalid composition basis")
        out[x["id"]]={"conditional_per_kg_dm":x["unit"]/x["dm"],"conditional_cp_kg_per_kg_as_is":x["dm"]*x["cp"],"nominal_unit":x["unit"]}
    return {"state":"historical-conditional-comparison","cases":out,"actual_market_known":False,"matched_recovery_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text()),as_is_assumption=True),indent=2))
