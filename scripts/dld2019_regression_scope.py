"""Historical regression rounded reporting audit; no refit or causal interpretation."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2019-regression-scope-v1.json"
def ratio_range(b,se,half=.005):
    if se<=half or half<=0:raise ValueError("invalid rounded standard error")
    v=[x/y for x in (b-half,b+half) for y in (se-half,se+half)]
    return min(v),max(v)
def audit(d):
    rr=[(d["r"]-.005)**2,(d["r"]+.005)**2]
    return {"selected":{x["id"]:{"displayed_ratio":x["b"]/x["se"],"rounded_compatible":ratio_range(x["b"],x["se"])[0]-.005<=x["t"]<=ratio_range(x["b"],x["se"])[1]+.005} for x in d["selected"]},
            "r2_rounding_compatible":max(rr[0],d["r2"]-.005)<=min(rr[1],d["r2"]+.005),
            "method_resolved":len(d["reported_methods"])==1 and d["reported_full_predictors"]==d["reported_equation_predictors"],
            "refit_or_causal_identified":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
