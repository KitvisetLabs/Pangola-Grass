"""Other-species synthetic accepted-output threshold, not farm or feed advice."""
import json
from fractions import Fraction
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-awg-g03t-utilization-v1.json"
def gate(d,*,reusable_fraction,single_fraction,assumed_uses):
    if type(assumed_uses) is not int or assumed_uses<=0:raise ValueError("invalid use")
    if reusable_fraction is None or single_fraction is None:return {"state":"insufficient-basis","actual_transfer":False}
    a,b=Fraction(reusable_fraction),Fraction(single_fraction)
    if not 0<a<=1 or not 0<b<=1:raise ValueError("invalid hypothetical fraction")
    k,m,c,n=(Fraction(d[x]) for x in ("capital","reusable_dm","single_cost","single_dm"))
    if min(k,m,c,n)<=0:raise ValueError("invalid cost")
    cutoff=k*n*b/(m*a*c)
    minimum=cutoff.numerator//cutoff.denominator+1 # strictly lower cost
    return {"state":"hypothetical-only","minimum_strictly_lower_uses":minimum,"at_assumed_uses_lower":assumed_uses>cutoff,"actual_transfer":False}
if __name__=="__main__":print(json.dumps(gate(json.loads(DATA.read_text()),reusable_fraction=".8",single_fraction="1",assumed_uses=24),indent=2))
