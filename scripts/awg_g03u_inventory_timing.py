"""Synthetic inventory timing and cost allocation, no actual Pangola commerce."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-awg-g03u-inventory-timing-v1.json"
def balance(capacity,init,seq,unit):
    if not all(type(x) is int and x>=0 for x in (capacity,init,unit)) or capacity==0 or init>capacity:raise ValueError("invalid basis")
    stock=init;incoming=overflow=withdrawn=unserved=0
    for step in seq:
        a,w=step["incoming"],step["withdraw"]
        if any(type(x) is not int or x<0 for x in (a,w)):raise ValueError("invalid quantity")
        incoming+=a;overflow+=max(0,stock+a-capacity);stock=min(capacity,stock+a)
        served=min(w,stock);withdrawn+=served;unserved+=w-served;stock-=served
    return {"incoming":incoming,"overflow":overflow,"withdrawn":withdrawn,"unserved":unserved,"end":stock,
            "mass_balanced":init+incoming==overflow+withdrawn+stock,"synthetic_input_cost":incoming*unit,"actual_market_or_quality_known":False}
if __name__=="__main__":
    d=json.loads(DATA.read_text());print(json.dumps([balance(d["capacity"],d["init"],d[x],d["cost_per_incoming"]) for x in ("sequence_a","sequence_b")],indent=2))
