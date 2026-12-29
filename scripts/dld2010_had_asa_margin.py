"""Historical reported aggregate margin audit, not current sale or financial advice."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-had-asa-margin-v1.json"
def audit(d):
    rows={r["id"]:{"printed":D(r["net"]),"derived":D(r["gross"])-D(r["cost"]),"yield":D(r["yield"])} for r in d["rows"]}
    changes={}
    for site in ("had","pg11"):
        a,b=rows[site+"_usual"],rows[site+"_trial"]
        changes[site]={k:b[k]-a[k] for k in ("printed","derived","yield")}
    return {"rows":rows,"changes":changes,"actual_market_known":False}
