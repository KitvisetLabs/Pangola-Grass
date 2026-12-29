"""Published two-cut scope arithmetic; no agricultural or market advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-boonpok-2026-two-cut-source-v1.json"
def audit(d):
    if d["plot_m2"]!=4 or d["rai_m2"]!=1600 or d["rate_labels"]!=[300,400] or d["second_cut_stat"]!="ns":
        raise ValueError("incompatible source scope")
    a,b=d["dm_rai_60"],d["dm_rai_second_105"]
    if len(a)!=2 or len(b)!=2 or any(type(v) not in (int,float) or v<=0 for v in a+b):
        raise ValueError("invalid source values")
    total=[x+y for x,y in zip(a,b)]
    return {"selected_two_cut_sum":total,"selected_rate_300_minus_400_sum":total[0]-total[1],
            "second_cut_400_minus_300":b[1]-b[0],
            "plot_rai_scale_first":[round(x*d["rai_m2"]/d["plot_m2"],1) for x in d["dm_plot_60"]],
            "selected_cumulative_claim_conflict":total[0]>total[1] and d["abstract_cumulative_claim_rate"]==400,
            "boundary":"published means only, no cumulative ANOVA or actual field/market/optimal rate"}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
