"""Historical example paid supplemental-water margin reserve; never a tariff."""
import json
from pathlib import Path
from decimal import Decimal as D
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-awg-dld-2024-water-budget-v1.json"
def stress(d,*,supplement_fraction,retain_margin_fraction):
    if d["actual_metered"] is not None:
        raise ValueError("scope is historical unmetered guideline only")
    s=D(str(supplement_fraction));q=D(str(retain_margin_fraction))
    if not 0<s<=1 or not 0<=q<=1:
        raise ValueError("invalid hypothetical fraction")
    out=[]
    for n,r,c in zip(d["harvests"],d["annual_revenue_thb_rai"],d["annual_cost_thb_rai"]):
        margin=D(r)-D(c)
        allowance=max(D(0),margin*(1-q))
        low,high=[D(n)*D(v)*1000*s for v in d["guidance_m3_rai_cycle"]]
        out.append({"historic_margin":str(margin),"paid_extra_cost_allowance":str(allowance),
                    "hypothetical_volume_l":[str(low),str(high)],
                    "allowance_per_l_range":[str(allowance/high),str(allowance/low)],
                    "existing_cost_kept":True,"not_tariff":True})
    return out
if __name__=="__main__": print(json.dumps(stress(json.loads(DATA.read_text()),supplement_fraction=0.1,retain_margin_fraction=0.5),indent=2))
