"""Historical silage paper internal consistency, not a grading or feeding tool."""
from decimal import Decimal
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r4909-silage-source-conditions-v1.json"
def audit(data):
    if data["current_lot_observations"] or data["current_market_observations"]:raise ValueError("historical only")
    s={k:Decimal(v) for k,v in data["selected"].items()}
    if any(not d.is_finite() or d<0 for d in s.values()):raise ValueError("invalid source number")
    return {"lactate_table_minus_abstract_pp":str(s["lactate_table_matching_row_pct_dm"]-s["lactate_abstract_pct_dm"]),
      "ph_row_exceeds_prose_limit":s["ph_other_additive_row"]>=s["ph_prose_upper_strict"],
      "butyrate_row_exceeds_discussion_limit":s["butyrate_table_matching_row_pct_dm"]>s["butyrate_discussion_upper"],
      "current_feed_safety_verified":False,"release_authorized":False,"current_price":None,"recommended_additive":None}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
