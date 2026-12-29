"""Historical questionnaire marginal bounds; no observed joint outcomes or market."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2019-gap-marginal-v1.json"
def count(p,n):
    if type(n) is not int or n<=0 or type(p) not in (int,float) or not 0<=p<=100:raise ValueError("invalid marginal")
    k=round(p*n/100)
    if abs(100*k/n-p)>.00500001:raise ValueError("incompatible rounded percentage")
    return k
def overlap(a,b,n):
    if not all(type(x) is int for x in (a,b,n)) or not 0<=a<=n or not 0<=b<=n or n<=0:raise ValueError("invalid count")
    return [max(0,a+b-n),min(a,b)]
def audit(d):
    n=d["n"];a,b,p,c=(count(d[k],n) for k in ("attitude_income","attitude_customers","attitude_price","attitude_more_cost"))
    w=[count(q,n) for q in d["practice_soil_water"]]
    return {"income_customers_joint_bounds":overlap(a,b,n),"price_more_cost_joint_bounds":overlap(p,c,n),"soil_water_counts":w,
            "soil_water_score_2_1_0":(2*w[0]+w[1])/n,"soil_water_score_2_1_3":(2*w[0]+w[1]+3*w[2])/n,
            "irrigation_rainwater_joint_bounds":overlap(count(d["irrigation_area"],n),count(d["main_rainwater"],n),n),
            "observed_joint_or_market_price_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
