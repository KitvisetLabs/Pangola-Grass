"""Historical on-farm denominator and source consistency only."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-virunrat-2009-onfarm-source-v1.json"
def audit(d):
    if d["farmer_rate_actual_consistency"] is not False:
        raise ValueError("source notes farmer rate inconsistent")
    if any(type(d[k]) not in (int,float) or d[k]<=0 for k in ["table4_r_npk_kg_rai","table4_st_n_kg_rai"]):
        raise ValueError("invalid denominator")
    r=d["table4_chaiprakarn_r_dm"]; st=d["table4_chaiprakarn_st_dm"]
    return {"sank_r_table4_minus_table3":round(d["sankamphaeng_table4_r_total"]-d["sankamphaeng_table3_r_total"],1),
            "sank_st_table4_minus_table3":round(d["sankamphaeng_table4_st_total"]-d["sankamphaeng_table3_st_total"],1),
            "chaiprakarn_dm_delta_r_minus_st":round(r-st,1),
            "r_dm_per_applied_npk":round(r/d["table4_r_npk_kg_rai"],1),
            "st_dm_per_applied_n":round(st/d["table4_st_n_kg_rai"],1),
            "source_replication_scope_conflict":d["replicates_abstract"][1]!=d["table3_footnote_replicates"],
            "boundary":"mixed denominator productivity, not actual marginal return, cost or market"}
if __name__=="__main__": print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
