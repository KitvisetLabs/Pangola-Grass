"""Independent hypothetical stock/service denominator, no actual sales or water."""
import json
from fractions import Fraction
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-awg-g03v-stock-cost-v1.json"
def cost_scope(d,*,end,accepted_fraction):
    k,s=d["paid"],d["served"]
    if any(type(x) is not int or x<0 for x in (k,s,end)) or s==0:raise ValueError("invalid basis")
    served=Fraction(k,s)
    if accepted_fraction is None:return {"state":"stock-quality-unknown","paid_per_served":str(served),"conditional_resource_cost":None,"actual_sale_cost_known":False}
    f=Fraction(accepted_fraction)
    if not 0<=f<=1:raise ValueError("invalid assumed fraction")
    return {"state":"hypothetical-only","paid_per_served":str(served),"conditional_resource_cost":str(Fraction(k)/(s+f*end)),"actual_sale_cost_known":False}
if __name__=="__main__":
    d=json.loads(DATA.read_text());print(json.dumps([cost_scope(d,end=d[k],accepted_fraction="1") for k in ("end_early","end_late")],indent=2))
