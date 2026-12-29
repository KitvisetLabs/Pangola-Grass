"""Historical buyer cost basis ambiguity, not price or ration guidance."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kku2018-hay-cost-basis-v1.json"
def audit(d):
    out={}
    for x in d["cases"]:
        if min(x["roughage"],x["concentrate"],x["concentrate_unit"],x["gain"],d["footnote_hay"],d["table_hay"])<=0:raise ValueError("invalid means")
        f=x["roughage"]*d["footnote_hay"]+x["concentrate"]*x["concentrate_unit"]
        t=x["roughage"]*d["table_hay"]+x["concentrate"]*x["concentrate_unit"]
        out[x["id"]]={"footnote_reconstructed":f,"table_reconstructed":t,"footnote_abs_delta":abs(f-x["daily"]),"table_abs_delta":abs(t-x["daily"]),"reported_ratio":x["reported_ratio"],"ratio_of_daily_mean":x["daily"]/x["gain"]}
    return {"cases":out,"actual_price_known":False,"unit_basis_resolved":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
