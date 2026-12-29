"""Independent arithmetic checks of selected historical source facts."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tudsri-1999-cut-n-source-v1.json"
def audit(d):
    cuts=d["cuts"]; total=d["total_dm_rai_mean"]
    if len(cuts)!=3 or len(total)!=3 or any(type(n) is not int or n<=0 for n in cuts+total):
        raise ValueError("invalid historical source shape")
    if d["chemical_statistical_analysis"] is not False:
        raise ValueError("source Table 2 notes no statistical analysis")
    means=[round(t/c,2) for t,c in zip(total,cuts)]
    return {"n_label_conflict":d["methods_n_label"]!=d["abstract_table_n_label"],
            "per_cut_recomputed":means,
            "per_cut_45_conflict":abs(means[1]-d["per_cut_printed"][1])>1,
            "oven_leaf_mean_recomputed":round(sum(d["leaf_oven_150_cells"])/3,2),
            "sun_leaf_mean_recomputed":round(sum(d["leaf_sun_150_cells"])/3,2),
            "claim":"historical descriptive only; no rate, price, feed or local performance"}
if __name__=="__main__":
    print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
