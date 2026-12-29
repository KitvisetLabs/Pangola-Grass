"""Historical buyer-side partial margin audit; no actual market or animal guidance."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2011-heifer-cost-scope-v1.json"
def audit(d):
    def group(g):
        listed=g["reported_feed"]+g["animal"];implied_sale=g["weight"]*d["assumed_sale_unit"]
        return {"daily_product":g["days"]*g["daily_feed"],"listed_cost":listed,"implied_sale":implied_sale,"partial_margin":implied_sale-listed}
    p,r=group(d["p"]),group(d["r"])
    return {"p":p,"r":r,"approx_partial_margin_gap":p["partial_margin"]-r["partial_margin"],"published_gap":d["p"]["published_margin"]-d["r"]["published_margin"],"full_profit_known":False,"actual_sale_verified":False}
def incremental_cost_condition(d,extra):
    if type(extra) not in (int,float) or extra<0:raise ValueError("invalid hypothetical differential")
    return audit(d)["published_gap"]-extra
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
