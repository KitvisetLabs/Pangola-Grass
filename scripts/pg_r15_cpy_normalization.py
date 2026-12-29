"""Historical quantity + hypothetical paid costs: same denominator on both axes."""
from fractions import Fraction as F
def audit(f):
    f=F(f)
    if f<0:raise ValueError("invalid")
    costs=(f+24,f+16);output=(F("1363.45"),F("1227.84"));cuts=(24,16)
    total=tuple(c/q for c,q in zip(costs,output))
    normalized=tuple((c/n)/(q/n) for c,q,n in zip(costs,output,cuts))
    wrong=tuple((c/n)/q for c,q,n in zip(costs,output,cuts))
    def rank(x):return "30" if x[0]<x[1] else "45" if x[0]>x[1] else "tie"
    return {"total_rank":rank(total),"normalized_rank":rank(normalized),"mixed_rank":rank(wrong),"exact_invariant":total==normalized,"actual_price_known":False}
