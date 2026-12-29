"""Cross-repo source-location and crop scope gate. No actual local inputs."""
import json
from decimal import Decimal
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kc-awg-scope-boundary-v1.json"
def audit(d,*,site,crop,source_status):
    if site!=d["site"]:return {"state":"site-mismatch","eligible_actual":False}
    if crop!=d["crop"]:return {"state":"crop-mismatch","eligible_actual":False}
    if source_status!="provisional-extraction-conflict":return {"state":"unverified-status","eligible_actual":False}
    p,s,a,t,y=(Decimal(d[k]) for k in ("printed_total","row_sum","row_area","row_tons","row_yield_claim"))
    if min(p,s,a,t,y)<=0:raise ValueError("invalid source basis")
    return {"state":"reconcile-primary-only","difference":str(s-p),"relative_percent":str((s-p)/p*100),"implied_ton_rai":str(t/a),"yield_ratio":str(y/(t/a)),"eligible_actual":False}
if __name__=="__main__":
    d=json.loads(DATA.read_text());print(json.dumps(audit(d,site=d["site"],crop=d["crop"],source_status="provisional-extraction-conflict"),indent=2))
