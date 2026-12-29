"""Conditional paired scenarios versus independent rectangular bounds."""
from fractions import Fraction as F
def audit(scenarios=None):
    if not scenarios:return {"joint_ranking":None,"independent_ranking":None,"actual_dependence_known":False}
    points=[]
    for f,a,b in scenarios:
        f,a,b=map(F,(f,a,b))
        if not 0<=f or not 0<a<=1 or not 0<b<=1:raise ValueError("invalid")
        t=(f+24)*F("1227.84")/((f+16)*F("1363.45"))
        points.append((t,a/b))
    joint=[q-t for t,q in points]
    ts,qs=zip(*points)
    rectangle=(min(qs)-max(ts),max(qs)-min(ts))
    def rank(l,u):return "30" if l>0 else "45" if u<0 else "unresolved"
    return {"joint_ranking":rank(min(joint),max(joint)),"independent_ranking":rank(*rectangle),"actual_dependence_known":False}
