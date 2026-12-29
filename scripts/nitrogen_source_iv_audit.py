"""Historical selected fact audit; no fertilizer or market advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tudsri-1999-n-source-iv-v1.json"
def audit(d):
    if d["days"]!=[30,45,60] or d["source_main_effect"]!=["ns"]*3 or d["cp_statistical_analysis"] is not False:
        raise ValueError("historical scope or inferential metadata mismatch")
    a,b=d["n18_split_dm"],d["n18_single_dm"]
    if len(a)!=3 or len(b)!=3 or any(type(x) is not int or x<=0 for x in a+b):
        raise ValueError("invalid data")
    diff=[x-y for x,y in zip(a,b)]
    return {"within_day_split_minus_single":diff,"always_positive":all(x>0 for x in diff),
            "source_descriptive_delta":[a-b for a,b in zip(d["ammonium_sulphate_dm"],d["urea_dm"])],
            "economic_boundary":"net incremental receipts require measured saleable DM, actual paid costs and terms; no price/rate recommendation"}
if __name__=="__main__": print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
