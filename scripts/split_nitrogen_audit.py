"""Historical source contrasts: matched sampling days only, no fertilizer recommendation."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tudsri-split-nitrogen-counterexample-v1.json"
def audit(data):
    if data["current_market_observations"] or data["local_field_observations"]:raise ValueError("historical only")
    seen=set();out=[]
    for row in data["selected_matched_pairs"]:
        key=(row["pair"],row["day_after_cutting"])
        if key in seen:raise ValueError("duplicate matched observation")
        seen.add(key)
        single=row["single_dm_kg_rai"];split=row["split_dm_kg_rai"]
        if any(type(v) is not int or v<=0 for v in (single,split)):raise ValueError("positive integer source facts")
        groups=row["groups"]
        if len(groups)!=2 or not all(isinstance(x,str) and x.isalpha() for x in groups):raise ValueError("explicit groups")
        out.append({"pair":key[0],"day_after_cutting":key[1],"split_minus_single_kg_rai":split-single,
             "different_printed_group":not bool(set(groups[0])&set(groups[1]))})
    return {"selected_contrasts":out,"all_selected_split_greater":all(r["split_minus_single_kg_rai"]>0 for r in out),
        "current_price":None,"recommended_rate":None,"field_effect_verified":False,"evidence_class":"calculated"}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
