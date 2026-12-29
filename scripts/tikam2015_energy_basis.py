"""Historical forage energy mass basis, not feeding/pricing advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2015-energy-basis-v1.json"
def audit(d):
    rows={r["id"]:r for r in d["rows"]}
    vals={k:{"as_is_me":r["dm"]*r["me"]/1000,"as_is_cp_g":r["dm"]*r["cp"]/1000} for k,r in rows.items()}
    return {"rows":vals,"dm_me_highest":max(rows,key=lambda k:rows[k]["me"]),"as_is_me_highest":max(vals,key=lambda k:vals[k]["as_is_me"]),"fresh_silage_me_group_overlap":bool(set(rows["fresh"]["me_group"])&set(rows["silage"]["me_group"])),"hay_fiber_digestibility_higher_than_silage":rows["hay"]["ndfd"]>rows["silage"]["ndfd"] and rows["hay"]["adfd"]>rows["silage"]["adfd"],"actual_cost_known":False}
