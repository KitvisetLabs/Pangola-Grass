"""Historical sample concentration and proxy limitations, not grade release."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld-2010-cluster-source-v1.json"
def audit(d):
    n=d["count_all"];mid=d["age_36_45_count"]
    if type(n) is not int or type(mid) is not int or not 0<mid<=n:
        raise ValueError("invalid sample scope")
    return {"sample_share_36_45_pct":round(mid/n*100,2),
            "last_cp_delta_pp":round(d["cp_ge_60"]-d["cp_46_60"],2),
            "interval_boundary_overlap":d["prior_upper_day"]>=d["last_lower_day"],
            "ddm_observed_minus_printed_prediction":round(d["in_vivo_ddm_selected"]-d["printed_predicted_ddm_selected"],2),
            "claim":"documentary source contrast, no current grade, lot, feed or market validation"}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
