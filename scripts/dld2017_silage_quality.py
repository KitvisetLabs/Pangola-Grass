"""Historical quality endpoint distinction and nominal DM unit conversions."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2017-silage-quality-v1.json"
def recovery(pre_kg,post_kg,pre_dm,post_dm):
    if pre_kg is None or post_kg is None:return None
    if not 0<pre_kg or not 0<=post_kg or not 0<pre_dm<=100 or not 0<post_dm<=100:raise ValueError("invalid basis")
    return post_kg*post_dm/(pre_kg*pre_dm)
def audit(d):
    p=d["pangola"];a=p["acids"];total=sum(a);ph=d["table_other_ph"]+[p["ph"]]
    if total<=0 or any(x<0 for x in a):raise ValueError("invalid acids")
    return {"acid_total":total,"shares":[100*x/total for x in a],"table_ph_range":[min(ph),max(ph)],
            "range_matches_text":d["printed_ph_range"]==[min(ph),max(ph)],
            "dm_concentration_pctpoint":p["post_dm"]-p["pre_dm"],"actual_dm_recovery":recovery(None,None,p["pre_dm"],p["post_dm"]),
            "conditional_cost_per_kg_dm":d["historical_silage_cost"]/(p["post_dm"]/100),
            "physical_score":p["physical_score"],"acid_score":p["acid_score"],"safety_or_market_certified":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
