"""Historical displayed precision overlap, not infer feeding outcomes."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2014-cattle-ration-v1.json"
def audit(d):
    rows={}
    for r in d["rows"]:
        g,a=D(r["gain"]),D(r["adg"])
        raw=((g-D(".05"))/90,(g+D(".05"))/90)
        printed=(a-D(".005"),a+D(".005"))
        rows[r["id"]]={"gain_per_90":g/90,"raw_interval":raw,"printed_interval":printed,"overlap":max(raw[0],printed[0])<=min(raw[1],printed[1])}
    return {"rows":rows,"actual_market_known":False}
