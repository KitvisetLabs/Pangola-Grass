"""Conditional paired versus independent acceptance, not actual quality or price."""
import json
from fractions import Fraction as F
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-awg-g03x-dependence-v1.json"
def audit(d,dependence=None):
    f=F(d["fresh_as_is"])/F(d["fresh_dm"]);h=F(d["hay_as_is"])/F(d["hay_dm"])
    l,u=map(F,d["hypothetical_acceptance"])
    if not 0<l<=u<=1:raise ValueError("invalid interval")
    if dependence=="hypothetical-common":
        lo,hi=sorted(((h-f)/l,(h-f)/u))
    else:
        lo,hi=h/u-f/l,h/l-f/u
    return {"low":float(lo),"high":float(hi),"ranking":"hay" if hi<0 else "fresh" if lo>0 else "unresolved","actual_dependence_known":False,"actual_local_market_known":False}
if __name__=="__main__":print(json.dumps({k:audit(json.loads(DATA.read_text()),k) for k in (None,"hypothetical-common")},indent=2))
