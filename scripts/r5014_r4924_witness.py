"""Same-batch historical witness and model/measurement distinction; no feed advice."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r5014-r4924-witness-v1.json"
def audit(d):
    p,m=d["r5014_prediction"],d["r4924_measured"]
    diff={k:p[k]-m[k] for k in p}
    rows={}
    for r in d["n_examples"]:
        q={k:D(str(v)) for k,v in r.items() if k!="id"}
        calc=q["intake"]-q["fecal"]-q["urine"]
        rows[r["id"]]={"arithmetic":str(calc),"reported":str(q["reported_retention"]),"difference":str(calc-q["reported_retention"])}
    return {"differences_prediction_minus_measured":diff,"same_batch_reported":d["same_batch"],"independent_replication_established":False,"table_unit_resolved":False,"rows":rows,"actual_local_quality_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
