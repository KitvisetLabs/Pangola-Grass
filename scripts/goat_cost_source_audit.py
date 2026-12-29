"""Historical goat feeding economics arithmetic discrepancy, not ration or market advice."""
from decimal import Decimal,ROUND_HALF_UP
from pathlib import Path
import json
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-wiyabot-goat-cost-source-v1.json"
def audit(data):
    if data["current_market_observations"] or data["local_field_observations"]:raise ValueError("historical only")
    s={k:Decimal(str(v)) for k,v in data["selected"].items()}
    if any(not d.is_finite() or d<=0 for d in s.values()):raise ValueError("invalid source input")
    gain=s["tmr3_final_kg"]-s["tmr3_initial_kg"]
    adg_gain=s["tmr3_adg_g_day"]*s["reported_days"]/1000
    ratio=s["tmr3_total_cost_thb_head"]/s["tmr3_reported_total_gain_kg"]
    return {"tmr3_final_minus_initial_kg":str(gain),"tmr3_reported_total_gain_kg":str(s["tmr3_reported_total_gain_kg"]),
       "tmr3_adg_times_stated_days_kg":str(adg_gain),"tmr3_cost_div_reported_gain_thb_kg":str(ratio.quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)),
       "tmr3_printed_cost_per_kg_gain":str(s["tmr3_reported_cost_thb_kg_gain"]),
       "tmr3_minus_tmr1_cost_head_thb":str(s["tmr3_total_cost_thb_head"]-s["tmr1_total_cost_thb_head"]),
       "tmr3_minus_tmr1_printed_cost_kg_thb":str(s["tmr3_reported_cost_thb_kg_gain"]-s["tmr1_reported_cost_thb_kg_gain"]),
       "economic_advantage_established":False,"current_price":None,"ration_recommendation":None}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
