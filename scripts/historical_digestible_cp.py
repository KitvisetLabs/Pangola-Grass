"""Derived normalized historical CP digestibility comparison; no diet or price claim."""
import json
from decimal import Decimal,InvalidOperation
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r4924-historical-cp-digestibility-v1.json"

def pct(x):
    if isinstance(x,bool):raise ValueError("numeric percentage")
    try:d=Decimal(str(x))
    except InvalidOperation:raise ValueError("numeric percentage") from None
    if not d.is_finite() or not 0<=d<=100:raise ValueError("invalid percentage")
    return d

def normalized_digestible_cp_kg(row):
    # per 100 kg DM conceptual basis, not a real lot or ration.
    return pct(row["cp_pct_dm"])*pct(row["cp_digest_pct"])/Decimal(100)

def study_summary(source):
    if source["current_market_observations"] or source["local_lot_observations"]:raise ValueError("historical only")
    rows={r["age_days"]:r for r in source["selected_facts"]}
    if len(rows)!=2 or len(source["selected_facts"])!=2 or set(rows)!={45,82}:raise ValueError("unexpected age treatment")
    a,b=(normalized_digestible_cp_kg(rows[age]) for age in (45,82))
    return {"normalized_45_day_kg":str(a),"normalized_82_day_kg":str(b),
        "absolute_difference_kg":str(a-b),"current_lot_cp":None,"current_price":None,
        "current_cost_per_digestible_cp_kg":None,"evidence_class":"calculated"}
if __name__=="__main__":print(json.dumps(study_summary(json.loads(DATA.read_text())),indent=2))
