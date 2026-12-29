"""Historical mixture basis ambiguity, not a feeding recipe."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kku2013-sheep-mixture-basis-v1.json"
def audit(d):
    dl,dp,cl,cp=map(D,(d["dm_legume"],d["dm_pangola"],d["cp_legume"],d["cp_pangola"]))
    rows={}
    for r in d["rows"]:
        x,printed=D(r["fraction"]),D(r["printed"])
        simple=x*cl+(1-x)*cp
        weighted=(x*dl*cl+(1-x)*dp*cp)/(x*dl+(1-x)*dp)
        rows[r["fraction"]]={"simple":float(simple),"dm_weighted":float(weighted),"simple_near":abs(simple-printed)<=D(".005"),"weighted_near":abs(weighted-printed)<=D(".005")}
    return {"rows":rows,"raw_blend_basis_known":False,"actual_quality_known":False}
