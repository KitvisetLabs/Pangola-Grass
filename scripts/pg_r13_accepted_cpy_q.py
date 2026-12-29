"""Conditional accepted-CP output sensitivity, not actual prices or feed advice."""
import json
from fractions import Fraction as F
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r13-accepted-cpy-q-v1.json"
def audit(d,f=None,r30=None,r45=None):
    if f is None:return {"threshold":None,"ranking":None,"actual_market_known":False}
    f=F(f)
    if f<0:raise ValueError("invalid")
    threshold=(f+d["cuts_30"])*F(d["cpy_total_45"])/((f+d["cuts_45"])*F(d["cpy_total_30"]))
    if r30 is None or r45 is None:return {"threshold":threshold,"ranking":None,"actual_market_known":False}
    a,b=F(r30),F(r45)
    if not 0<a<=1 or not 0<b<=1:raise ValueError("invalid acceptance")
    q=a/b
    return {"threshold":threshold,"ranking":"30" if q>threshold else "45" if q<threshold else "tie","actual_market_known":False}
