"""Historical buyer-side feed-cost accounting; not a ration, quote or inference."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2009-calf-cost-basis-v1.json"
def audit(d):
    out={}
    for c in d["cases"]:
        if min(c["hay"],c["concentrate"],c["hay_assumed_price"],c["gain"],d["concentrate_assumed_price"])<=0:raise ValueError("invalid historical means")
        cost=c["hay"]*c["hay_assumed_price"]+c["concentrate"]*d["concentrate_assumed_price"]
        out[c["id"]]={"ratio_of_means":cost/c["gain"],"reconstructed_daily":cost,"reported_ratio":c["reported_ratio"],"daily_delta":cost-c["reported_cost"]}
    return {"cases":out,"statistical_superiority_claim":False,"actual_price_or_full_cost_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
