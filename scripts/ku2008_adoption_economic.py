"""Historical selected survey stages, not observed sales or savings."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-ku2008-adoption-economic-v1.json"
def audit(d):
    rows={}
    for r in d["rows"]:
        n=sum(r["counts"])
        mean=D(sum((i+1)*v for i,v in enumerate(r["counts"])))/D(n)
        rows[r["id"]]={"n":n,"mean":mean,"reported_agrees":mean.quantize(D(".01"))==D(r["reported"]),"trial_or_adoption":sum(r["counts"][3:])}
    a,b=rows["cost_reduction"]["trial_or_adoption"],rows["sale"]["trial_or_adoption"]
    return {"rows":rows,"intersection_bounds":(max(0,a+b-d["n"]),min(a,b)),"actual_market_known":False}
