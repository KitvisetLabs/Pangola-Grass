"""Historical conditional as-is DM ranking with independent usable fractions."""
import json
from fractions import Fraction as F
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r5013-accepted-dm-v1.json"
def compare(d,*,as_is,fresh_accept,hay_accept):
    if as_is is not True or fresh_accept is None or hay_accept is None:return {"state":"unresolved","actual_market_known":False}
    fa,ha=F(fresh_accept),F(hay_accept)
    if not 0<=fa<=1 or not 0<=ha<=1:raise ValueError("invalid hypothetical fraction")
    if not fa or not ha:return {"state":"no-comparable-accepted-output","actual_market_known":False}
    f=F(d["fresh"]["unit"])/F(d["fresh"]["dm"]);h=F(d["hay"]["unit"])/F(d["hay"]["dm"])
    fc=f/fa;hc=h/ha
    return {"state":"conditional-only","hay_relative_threshold":str(h/f),"fresh_cost":str(fc),"hay_cost":str(hc),"lower":"hay" if hc<fc else "fresh" if fc<hc else "tie","actual_market_known":False}
if __name__=="__main__":print(json.dumps(compare(json.loads(DATA.read_text()),as_is=True,fresh_accept="1",hay_accept=".7"),indent=2))
