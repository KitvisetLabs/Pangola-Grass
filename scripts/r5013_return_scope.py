"""Historical reported buyer-side aggregate accounting reconciliation."""
import json
from pathlib import Path
from decimal import Decimal as D
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r5013-return-scope-v1.json"
def audit(d):
    out={}
    for c in d["cases"]:
        x={k:D(str(v)) for k,v in c.items() if k!="id"}
        out[c["id"]]={"component_cost":str(x["animal"]+x["feed"]),"printed_cost":str(x["printed_cost"]),"prose_cost":str(x["prose_cost"]),"implied_cost_from_reported_return":str(x["reported_revenue"]-x["reported_return"]),"return_using_printed_cost":str(x["reported_revenue"]-x["printed_cost"]),"reported_return":str(x["reported_return"])}
    return {"cases":out,"full_profit_known":False,"actual_local_pangola_transaction":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
