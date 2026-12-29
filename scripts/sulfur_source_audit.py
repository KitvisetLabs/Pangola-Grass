"""Historical source balance arithmetic; no agronomic instruction."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-isuwan-2007-sulfur-source-v1.json"
def audit(d):
    a=d["ammonium_sulfate_kg_rai"];u=d["urea_kg_rai"]
    if len(a)!=3 or len(u)!=3 or any(type(x) not in (int,float) or x<0 for x in a+u):
        raise ValueError("invalid historical mass")
    n=[round(x*d["ammonium_sulfate_n_fraction"]+y*d["urea_n_fraction"],3) for x,y in zip(a,u)]
    return {"apparent_n_kg_rai":n,"nominal_n_delta":[round(x-d["methods_n_kg_per_rai"],3) for x in n],
            "dm_6week_linear_significance":d["linear_p_dm_6week"]<0.05,
            "cp_6week_linear_significance":d["linear_p_cp_6week"]<0.05,
            "dm_2week_linear_significance":d["linear_p_dm_2week"]<0.05,
            "scope":"historical compound treatment only; no sulfur-specific causal, feeding or price claim"}
if __name__=="__main__": print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
