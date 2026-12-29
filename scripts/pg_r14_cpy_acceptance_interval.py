"""Conditional independent acceptance and fixed/cut-cost intervals."""
import json
from fractions import Fraction as F
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r14-cpy-acceptance-interval-v1.json"
def audit(d,f=None,a=None,b=None):
    if any(x is None for x in (f,a,b)):return {"ranking":None,"actual_market_known":False}
    fl,fu=map(F,f);al,au=map(F,a);bl,bu=map(F,b)
    if not 0<=fl<=fu or not 0<al<=au<=1 or not 0<bl<=bu<=1:raise ValueError("bad interval")
    def t(x):return (x+d["cuts30"])*F(d["cpy45"])/((x+d["cuts45"])*F(d["cpy30"]))
    ql,qu=al/bu,au/bl
    tl,tu=t(fu),t(fl)
    return {"q":(ql,qu),"threshold":(tl,tu),"ranking":"30" if ql>tu else "45" if qu<tl else "unresolved","actual_market_known":False}
