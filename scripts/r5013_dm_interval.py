"""Exact robust conditional accepted-DM ranking across hypothetical intervals."""
import json
from fractions import Fraction as F
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r5013-dm-interval-v1.json"
def robust(d,*,as_is,fresh_range,hay_range):
    if as_is is not True or fresh_range is None or hay_range is None:return {"state":"unresolved","actual_market_known":False}
    fl,fu=map(F,fresh_range);hl,hu=map(F,hay_range)
    if not 0<=fl<=fu<=1 or not 0<=hl<=hu<=1:raise ValueError("invalid fraction interval")
    if not fl or not hl:return {"state":"unbounded-or-zero-output","actual_market_known":False}
    f=F(d["fresh"]["unit"])/F(d["fresh"]["dm"]);h=F(d["hay"]["unit"])/F(d["hay"]["dm"])
    low=h/hu-f/fl;high=h/hl-f/fu
    winner="hay" if high<0 else "fresh" if low>0 else "not-robust"
    return {"state":"conditional-only","winner":winner,"hay_minus_fresh":[str(low),str(high)],"actual_market_known":False}
if __name__=="__main__":print(json.dumps(robust(json.loads(DATA.read_text()),as_is=True,fresh_range=["1","1"],hay_range=[".7",".8"]),indent=2))
