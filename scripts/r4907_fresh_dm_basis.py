"""Historical fresh denominator scope; preserve distinct reported values."""
import json
from fractions import Fraction as F
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r4907-fresh-dm-basis-v1.json"
def audit(d):
    result={}
    for r in d["rows"]:
        f=r["fresh1"]+r["fresh2"];m=r["dm1"]+r["dm2"]
        result[str(r["rate"])]={"simple_fresh_mean":float(F(f,2)),"reported_minus_simple":float(F(r["fresh_printed"])-F(f,2)),"two_year_dm_fraction_pct":float(F(m*100,f)),"ratio_using_printed_fresh_mean_pct":float(F(m*100,2*r["fresh_printed"])),"printed_dm_pct":r["dm_pct_printed"]}
    return {"rows":result,"raw_weighting_known":False,"actual_local_quality_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
