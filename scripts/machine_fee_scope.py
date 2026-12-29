"""Historical machine-fee arithmetic interpretation; not price or investment advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-machine-fee-scope-v1.json"
def audit(d):
    c=d["historical_machine_operating_cost_per_bale"];lo=d["historical_suggested_service_fee_low"];hi=d["historical_suggested_service_fee_high"]
    return {"revenue_twice_cost":round(2*c,2),"surplus_twice_cost_revenue":round(3*c,2),
      "listed_remainders":[round(lo-c,2),round(hi-c,2)],"listed_surplus_cost_ratio":[round((lo-c)/c,4),round((hi-c)/c,4)],
      "five_year_payback_verified":False,"current_fee_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
