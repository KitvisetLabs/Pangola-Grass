"""Historical JICA/DLD table arithmetic; not corrected results or advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-jica2004-cost-scope-v1.json"
def audit(d):
    cases={}
    for c in d["cases"]:
        total=c["variable"]+c["fixed"];gap=round(total-c["total"],2)
        cases[c["id"]]={"sum_cost":round(total,2),"gap":gap,"gap_equals_fixed_depr":gap==c["fixed_depreciation"],
           "printed_net":round(c["gross"]-c["total"],2),"arithmetic_sensitivity_net":round(c["gross"]-total,2)}
    return {"cases":cases,"full_cost_proven":False,"irrigated_difference_sensitivity":round(cases["irrigated_pangola"]["arithmetic_sensitivity_net"]-cases["irrigated_paddy"]["arithmetic_sensitivity_net"],2),
      "nonirrigated_difference_sensitivity":round(cases["nonirrigated_pangola"]["arithmetic_sensitivity_net"]-cases["nonirrigated_paddy"]["arithmetic_sensitivity_net"],2)}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
