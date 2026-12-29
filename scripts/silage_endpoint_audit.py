"""Historical silage concentration/stability source contrasts, not release criteria."""
from decimal import Decimal
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r5008-silage-endpoint-v1.json"
def audit(data):
    if data["current_lot_observations"] or data["current_market_observations"]:raise ValueError("historical only")
    if data["actual_matched_bag_mass_kg"] is not None:raise ValueError("no source mass basis")
    rows={r["day"]:r for r in data["selected"]}
    if len(rows)!=3 or len(data["selected"])!=3 or set(rows)!={0,18,21}:raise ValueError("unexpected source days")
    a,b=rows[18],rows[21]
    ph=Decimal(b["ph"])-Decimal(a["ph"])
    lactate=Decimal(b["lactate_pct_dm"])-Decimal(a["lactate_pct_dm"])
    dm=Decimal(b["dm_pct"])-Decimal(rows[0]["dm_pct"])
    return {"ph_change_18_to_21":str(ph),"lactate_pct_dm_change_18_to_21":str(lactate),
       "dm_concentration_pp_change_0_to_21":str(dm),
       "last_observed_ph_group_differs":a["ph_group"]!=b["ph_group"],
       "last_observed_lactate_group_differs":a["lactate_group"]!=b["lactate_group"],
       "stability_established":False,"actual_dm_mass_loss_kg":None,
       "feed_safety_verified":False,"current_price":None,"release_authorized":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
