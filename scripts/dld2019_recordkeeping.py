"""Historical self-reported practice marginals; no actual certification."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2019-recordkeeping-v1.json"
def count(p,n):
    if type(n) is not int or n<=0 or type(p) not in (int,float) or not 0<=p<=100:raise ValueError("invalid marginal")
    k=round(p*n/100)
    if abs(k*100/n-p)>.00500001:raise ValueError("incompatible rounding")
    return k
def bounds(xs,n):
    if not xs or type(n) is not int or n<=0 or not all(type(x) is int and 0<=x<=n for x in xs):raise ValueError("invalid counts")
    return [max(0,sum(xs)-(len(xs)-1)*n),min(xs)]
def audit(d):
    n=d["n"];p={k:count(v,n) for k,v in d["always_pct"].items()}
    return {"marginal_counts":p,"all_four_bounds":bounds(list(p.values()),n),
            "purchase_calendar_bounds":bounds([p["purchase_record"],p["field_calendar"]],n),
            "weather_moisture_bounds":bounds([p["weather_check"],p["moisture_check"]],n),
            "actual_joint_known":False,"certification_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
