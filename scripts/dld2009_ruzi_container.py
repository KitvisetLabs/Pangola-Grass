"""Other-species historical container cost comparator, no procurement or feed advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2009-ruzi-container-v1.json"
def audit(d,*,assumed_uses):
    r=d["reusable"];s=d["single_use"]
    if type(assumed_uses) is not int or assumed_uses<=0:raise ValueError("invalid uses")
    if d["species"]!="ruzi" or min(r["kg_dm"],s["kg_dm"],r["cost_per_use"],s["cost_per_use"],r["estimated_uses"])<=0:raise ValueError("wrong scope")
    capital=r["cost_per_use"]*r["estimated_uses"];a=capital/r["kg_dm"]/assumed_uses;b=s["cost_per_use"]/s["kg_dm"]
    return {"implied_capital_rounded_input":capital,"reusable_per_kg_dm":a,"single_per_kg_dm":b,"arithmetic_lower":"reusable" if a<b else "single" if a>b else "tie",
            "pangola_transfer_valid":False,"safety_or_procurement":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text()),assumed_uses=15),indent=2))
