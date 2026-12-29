"""Historical table/prose discrepancy and early establishment scope."""
import json
from fractions import Fraction as F
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r4907-early-coverage-v1.json"
def audit(d):
    t=d["table3"];a=t["low_early"]+t["low_later"];b=[a[0],t["prose_second"]]+a[2:]
    q=d["table4"]
    return {"second_cut_discrepancy":a[1]-b[1],"table_mean":float(F(sum(a),len(a))),"prose_mean":float(F(sum(b),len(b))),"early_density_ratio":[float(F(x,y)) for x,y in zip(t["low_early"],t["high_early"])],"annual_dm_differences":[q["high_first"]-q["low_first"],q["high_second"]-q["low_second"]],"actual_local_acceptance_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
