"""Selected historical 2007 reported economics, only descriptive arithmetic."""
import json
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP,InvalidOperation
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kalasin-2007-commercial-economics-v1.json"
def positive(v):
    if isinstance(v,bool):raise ValueError("numeric source")
    try:d=Decimal(str(v))
    except InvalidOperation:raise ValueError("numeric source") from None
    if not d.is_finite() or d<=0:raise ValueError("nonpositive source")
    return d
def round2(v):return str(v.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
def summarize(data):
    if data["current_market_observations"] or data["local_field_observations"]:raise ValueError("historical source only")
    if data["metered_supplemental_water_m3_ha"] is not None:raise ValueError("no measured water volume in source")
    rows={r["scheme"]:r for r in data["selected_pangola_facts"]}
    if len(rows)!=2 or len(data["selected_pangola_facts"])!=2 or set(rows)!={"rainfed","intensive_bundle"}:
        raise ValueError("unexpected treatment")
    out={}
    for scheme,r in rows.items():
        cost=positive(r["cost_thb_ha"]);revenue=positive(r["revenue_kthb_ha"])*1000
        dm=positive(r["dry_t_ha"])*1000;profit=revenue-cost
        if Decimal(round2(profit/1000))!=positive(r["reported_profit_kthb_ha"]):raise ValueError("reported profit mismatch")
        out[scheme]={"arithmetic_profit_thb_ha":str(profit),
          "arithmetic_cost_thb_per_reported_kg_dm":round2(cost/dm),
          "reported_dm_kg_per_rai":str(dm/Decimal("6.25"))}
    return {"historical_descriptive":out,"current_price":None,"current_net_profit":None,
            "marginal_water_productivity_kg_m3":None,"water_value_thb_m3":None,"evidence_class":"calculated"}
if __name__=="__main__":print(json.dumps(summarize(json.loads(DATA.read_text())),indent=2))
