"""Historical TDN/RFV formula and rounded-input interval audit."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2017-tdn-rfv-precision-v1.json"
def audit(d):
    def t(a):return D("4.898")+D("89.796")*(D("1.0876")-D(".0127")*a)
    def r(a,n):return (D("88.9")-D(".779")*a)*(120/n)/D("1.29")
    h=D(".005");out={}
    for row in d["rows"]:
        a,n,tv,rv=map(lambda v:D(str(v)),(row["adf"],row["ndf"],row["tdn"],row["rfv"]))
        out[row["id"]]={"tdn_formula":float(t(a)),"rfv_formula":float(r(a,n)),"tdn_overlap":t(a+h)<=tv+h and t(a-h)>=tv-h,"rfv_overlap":r(a+h,n+h)<=rv+h and r(a-h,n-h)>=rv-h}
    return {"rows":out,"raw_sample_aggregation_known":False,"actual_quality_known":False}
