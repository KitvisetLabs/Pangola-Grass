"""Conditional paid-water denominator; never a market estimate or farm advice."""
import json,math
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-awg-g03p-cost-boundary-v1.json"
def scenario(d,*,scope,water_included):
    if scope!="hypothetical-incoming-mass" or type(water_included) is not bool:return {"state":"insufficient-basis","actual_market_known":False}
    a,u,b,w,r=(d[k] for k in ("input_kg","unit_cost","saleable_kg","water_m3","historical_other_site_rate"))
    if not all(type(x) in (int,float) and math.isfinite(x) for x in (a,u,b,w,r)) or not 0<b<=a or min(u,w,r)<0:raise ValueError("invalid synthetic cost basis")
    base=a*u;extra=0 if water_included else w*r
    return {"state":"hypothetical-only","base_per_saleable":base/b,"incremental_water_per_saleable":extra/b,"combined_per_saleable":(base+extra)/b,"actual_market_known":False}
if __name__=="__main__":print(json.dumps(scenario(json.loads(DATA.read_text()),scope="hypothetical-incoming-mass",water_included=False),indent=2))
